import json
import os
import sys
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient

from skills.cyinstaller import APP_ID, CyInstaller, EngineError, installation_record
from skills.updates import Updater
from skills.store import Store
from skills.server import create_app
from skills import cyinstaller, runtime


@pytest.fixture
def engine(tmp_path):
    root = tmp_path / 'installed app'
    directory = root / '_cyinstall'
    directory.mkdir(parents=True)
    for name in ('cyinstall', 'cyinstall-ui'):
        name += '.exe' if sys.platform == 'win32' else ''
        (directory / name).write_bytes(b'fixture')
    record = {'schema_version': 1, 'app_id': APP_ID, 'scope': 'user',
              'install_dir': str(root), 'paths': {'data': str(tmp_path / 'retained library')},
              'options': {'start_with_windows': False}}
    (directory / 'app-install.json').write_text(json.dumps(record), encoding='utf-8')
    return CyInstaller(root, production=True, relaunch_args=['--headless', '--port', '18765'])


def respond(monkeypatch, result, returncode=None, prefix=''):
    calls = []
    def run(args, **kwargs):
        calls.append((args, kwargs))
        return SimpleNamespace(returncode=result['code'] if returncode is None else returncode,
                               stdout=prefix + json.dumps(result) + '\n', stderr='')
    monkeypatch.setattr(cyinstaller.subprocess, 'run', run)
    return calls


@pytest.mark.parametrize('code', [0, 100, 102])
def test_engine_uses_last_result_and_installed_paths(engine, monkeypatch, code):
    result = {'v': 1, 'type': 'result', 'code': code, 'status': 'up_to_date'}
    calls = respond(monkeypatch, result, prefix='{"v":1,"type":"progress","percent":20}\n')
    assert engine.run('check', '--auto', accepted=(0, 100, 102)) == result
    args, kwargs = calls[0]
    assert args[0] == str(engine.cli) and args[-2:] == ['check', '--auto']
    assert kwargs['cwd'] == engine.directory and kwargs['timeout'] == 45
    assert '--no-elevate' in args and '--json' in args


@pytest.mark.parametrize('result,exitcode', [
    ({'v':1,'type':'progress','code':0}, 0),
    ({'v':2,'type':'result','code':0}, 0),
    ({'v':1,'type':'result','code':0}, 5),
    ({'v':1,'type':'result','code':'0'}, 0)])
def test_malformed_or_mismatched_result_is_never_success(engine, monkeypatch, result, exitcode):
    respond(monkeypatch, result, exitcode)
    with pytest.raises(EngineError, match='Invalid CyInstaller response'):
        engine.run('check')


def test_engine_errors_keep_actionable_details(engine, monkeypatch):
    result = {'v':1,'type':'result','code':10,'status':'error','message':'An operation already owns the lock'}
    respond(monkeypatch, result)
    with pytest.raises(EngineError) as failure:
        engine.run('check')
    assert failure.value.code == 10 and failure.value.result == result


def test_unmanaged_production_requires_setup_and_development_never_runs_engine(tmp_path, monkeypatch):
    monkeypatch.setattr(cyinstaller.subprocess, 'run', lambda *a, **kw: pytest.fail('No updater fallback'))
    old = CyInstaller(tmp_path, production=True)
    assert old.mode == 'migration'
    with pytest.raises(EngineError): old.run('check')
    development = CyInstaller(tmp_path, production=False)
    updater = Updater(Store(tmp_path / 'library'), engine=development)
    assert updater.check(automatic=True)['status'] == 'development'
    assert not updater.snapshot()['automatic']
    (tmp_path / '_cyinstall').mkdir()
    assert old.mode == 'repair'


def test_metadata_paths_are_used_without_creating_receipts(engine, monkeypatch):
    monkeypatch.setattr(runtime, 'root_path', lambda: engine.root)
    assert runtime.default_data() == engine.root.parent / 'retained library'
    metadata = engine.directory / 'app-install.json'
    before = metadata.read_bytes()
    assert installation_record(engine.root)['app_id'] == APP_ID
    assert before == metadata.read_bytes()
    record = json.loads(before); record['app_id'] = 'another.app'
    metadata.write_text(json.dumps(record))
    assert engine.mode == 'repair'
    with pytest.raises(EngineError): runtime.default_data()


def test_receipt_cannot_point_to_another_installation(engine, monkeypatch):
    respond(monkeypatch, {'v':1,'type':'result','code':0,
                         'app':{'app_id':APP_ID, 'install_dir':str(engine.root / 'different')}})
    with pytest.raises(EngineError, match='another installation'): engine.validate()


def test_window_later_does_not_exit_or_launch_twice(engine, monkeypatch):
    calls = []
    class Window:
        def poll(self): return None
    monkeypatch.setattr(cyinstaller.subprocess, 'Popen', lambda args, **kw: (calls.append((args, kw)) or Window()))
    engine.open_window(lang='fr')
    engine.open_window()
    assert len(calls) == 1
    args, kwargs = calls[0]
    assert args[:3] == [str(engine.ui), 'update', 'ui']
    assert args[args.index('--wait-pid')+1] == str(os.getpid())
    assert '--relaunch' in args and '--headless' in args[-1] and '--port 18765' in args[-1]
    assert kwargs['cwd'] == engine.directory


class FakeEngine:
    mode = 'managed'
    def __init__(self):
        self.pref = {'automatic':True,'channel':'stable','auto_download':False}
        self.calls = []
        self.result = {'code':100,'status':'available','latest_version':'0.11.0'}
    def validate(self): pass
    def settings(self): return dict(self.pref)
    def configure(self, body): self.pref.update(body); return self.settings()
    def check(self, automatic=False):
        self.calls.append(automatic)
        if isinstance(self.result, Exception): raise self.result
        return self.result
    def window_active(self): return self.calls[-1:] == ['window']
    def open_window(self, **kwargs): self.calls.append('window')


def test_manual_vs_auto_codes_offline_and_old_preferences(tmp_path):
    engine = FakeEngine(); store = Store(tmp_path)
    store.set_setting('updates_automatic','false')
    store.set_setting('updates_token','unused old encrypted credential')
    updater = Updater(store, engine=engine)
    assert updater.check()['available'] and engine.calls == [False]
    assert not engine.pref['automatic']
    engine.result = {'code':102,'status':'ready','latest_version':'0.11.0'}
    assert updater.check(automatic=True)['status'] == 'ready'
    assert engine.calls[-1] is True
    engine.result = {'code':0,'status':'up_to_date','offline':True}
    assert updater.check()['status'] == 'cached'
    engine.result = {'code':0,'status':'skipped'}
    assert updater.check()['status'] == 'idle'
    engine.result = EngineError('Signature does not match the publisher key',4,{'code':4})
    failed = updater.check()
    assert failed['status'] == 'error' and failed['engine_code'] == 4 and not failed['available']
    assert 'Signature' in failed['message'] and failed['engine_result'] == {'code':4}
    assert updater.install()['status'] == 'window' and engine.calls[-1] == 'window'
    assert store.setting('updates_token') == 'unused old encrypted credential'


def test_update_api_auth_and_engine_preferences(tmp_path):
    engine = FakeEngine()
    app = create_app(tmp_path, engine=engine)
    with TestClient(app, base_url='http://127.0.0.1:8765') as client:
        for method,path in [('GET','/api/updates'),('PUT','/api/updates/settings'),('POST','/api/updates/check'),('POST','/api/updates/install')]:
            assert client.request(method,path,json={}).status_code == 401
        client.post('/api/session',json={'token':app.state.store.setting('admin_token')})
        r=client.put('/api/updates/settings',json={'automatic':False,'channel':'beta','auto_download':True})
        assert r.status_code == 200 and r.json()['channel'] == 'beta' and r.json()['auto_download']
        assert client.put('/api/updates/settings',json={'token':'obsolete'}).status_code == 422
        assert client.put('/api/updates/settings',json={'channel':'other'}).status_code == 422
        assert client.post('/api/updates/check',json={}).json()['available']
        assert client.post('/api/updates/install',json={}).json()['status'] == 'window'


@pytest.mark.skipif(sys.platform != 'win32', reason='Windows relocated process tracking')
def test_relocated_window_is_tracked_by_its_own_calling_pid(engine, monkeypatch):
    import pythoncom
    import win32com.client
    engine.window = SimpleNamespace(poll=lambda: 0)
    engine.window_started = 0
    monkeypatch.setattr(pythoncom, 'CoInitialize', lambda: None)
    monkeypatch.setattr(pythoncom, 'CoUninitialize', lambda: None)
    lines = [SimpleNamespace(CommandLine=f'cyinstall-ui.exe update ui --wait-pid {os.getpid()} --app {APP_ID}')]
    monkeypatch.setattr(win32com.client, 'GetObject', lambda _: SimpleNamespace(ExecQuery=lambda _: lines))
    assert engine.window_active()
    lines[0].CommandLine = f'cyinstall-ui.exe update ui --wait-pid {os.getpid()+1} --app {APP_ID}'
    assert not engine.window_active()
    lines[0].CommandLine = f'cyinstall-ui.exe update ui --wait-pid {os.getpid()} --app another.product'
    assert not engine.window_active()


def test_startup_103_hands_off_to_rollback_window(engine, monkeypatch):
    monkeypatch.setattr(engine, 'validate', lambda: None)
    monkeypatch.setattr(engine, 'run', lambda *a, **kw: {'code':103, 'status':'rollback_suggested'})
    opened=[]
    monkeypatch.setattr(engine, 'open_window', lambda action: opened.append(action))
    assert engine.startup()['code'] == 103 and opened == ['startup']
