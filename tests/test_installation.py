import json
from pathlib import Path
import sqlite3
import sys

import pytest

from skills.installation import migrate_data, reconnect_existing
from skills.store import Store, Method
from skills.mcp_setup import MCPSetup, read_config
from skills import runtime


def test_installer_keeps_product_folder_and_custom_location():
    manifest = json.loads((Path(__file__).resolve().parents[1] / '.cyinstaller/cyinstaller.json').read_text(encoding='utf-8'))
    assert manifest['app']['id'] == 'mrmybal.cyaicodex'
    assert manifest['app']['name'] == 'CyAICodex'
    assert manifest['install']['default_dir']['user'] == '{programs}/' + manifest['app']['name']
    assert manifest['install']['allow_custom_dir'] is True
    assert manifest['install']['scopes'] == ['user']
    assert manifest['paths']['data'] == '{localappdata}/CyAICodex/data'
    assert all(s['name'] == '{app.name}' for s in manifest['integration']['shortcuts'])


def test_migration_keeps_original_and_refuses_existing_library(tmp_path):
    source = tmp_path / 'portable/data'; target = tmp_path / 'installed/data'
    store = Store(source)
    method = store.save(Method(title='Migration fixture', content='Keep this method.'))
    (source / 'images').mkdir(); (source / 'images/example.png').write_bytes(b'example image')
    migrate_data(source, target)
    copied = Store(target)
    assert copied.get(method['id'])['content'] == 'Keep this method.'
    assert (target / 'images/example.png').read_bytes() == b'example image'
    assert store.get(method['id'])['content'] == 'Keep this method.'
    assert copied.setting('admin_token') == store.setting('admin_token')
    with pytest.raises(ValueError): migrate_data(source, target)
    assert copied.get(method['id'])['content'] == 'Keep this method.'


@pytest.mark.parametrize('client', ['codex', 'claude_desktop', 'opencode'])
def test_all_clients_launch_same_executable_and_preserve_old_token(tmp_path, client):
    binary = 'CyAICodex.exe' if sys.platform == 'win32' else 'CyAICodex'
    root = tmp_path / 'app'; root.mkdir(); (root / binary).write_bytes(b'fixture')
    store = Store(tmp_path / 'data')
    setup = MCPSetup(store, 8765, root)
    entry = setup.entry(client, 'token-fixture')
    cmd = entry['command'] if isinstance(entry['command'], list) else [entry['command'], *entry['args']]
    assert cmd[0] == str(root / binary) and '--mcp-stdio' in cmd and '--data-dir' in cmd
    assert setup.token(client, entry) == 'token-fixture'
    assert setup.managed(client, entry)
    if client != 'claude_desktop':
        old = {'url': setup.url, 'http_headers' if client == 'codex' else 'headers': {'Authorization': 'Bearer token-fixture'}}
    else:
        old = {'command': str(root / 'CyAICodex-MCP.exe'), 'args': ['--mcp-stdio', '--port', '8765'], 'env': {'CYAICODEX_MCP_TOKEN': 'token-fixture'}}
    assert setup.managed(client, old) and setup.token(client, old) == 'token-fixture'


def test_reconnect_does_not_replace_unrelated_client_config(tmp_path, monkeypatch):
    store = Store(tmp_path / 'data')
    root = tmp_path / 'app'; root.mkdir(); (root / 'CyAICodex.exe').write_bytes(b'fixture')
    config = tmp_path / 'config.toml'
    config.write_text('[mcp_servers.cyaicodex]\nurl="http://127.0.0.1:8765/mcp"\nenabled=false\n[mcp_servers.cyaicodex.http_headers]\nAuthorization="Bearer saved-fixture"\n[mcp_servers.other]\ncommand="untouched"\n')
    monkeypatch.setattr('skills.mcp_setup.root_path', lambda: root)
    monkeypatch.setattr('skills.mcp_setup.CLIENTS', {'codex': 'Codex'})
    monkeypatch.setattr('skills.mcp_setup.config_path', lambda _: config)
    reconnect_existing(store)
    _, data, _ = read_config('codex', config)
    assert data['mcp_servers']['other']['command'] == 'untouched'
    entry = data['mcp_servers']['cyaicodex']
    assert entry['enabled'] is False
    assert entry['env']['CYAICODEX_MCP_TOKEN'] == 'saved-fixture'
    assert 'url' not in entry
    assert list((tmp_path / '.cyaicodex-backups').iterdir())


def test_bridge_does_not_start_another_application_on_occupied_port(tmp_path, monkeypatch):
    import httpx
    monkeypatch.setattr(runtime, 'maintenance_active', lambda: False)
    monkeypatch.setattr(runtime.httpx, 'get', lambda *a, **kw: httpx.Response(200, json={'app': 'unrelated'}))
    monkeypatch.setattr(runtime, 'launch_independent', lambda _: pytest.fail('Must not launch'))
    with pytest.raises(RuntimeError, match='another application'): runtime.ensure_server(8765, tmp_path)


def test_existing_server_stays_accessible_while_engine_stages_update(tmp_path, monkeypatch):
    import httpx
    monkeypatch.setattr(runtime, 'maintenance_active', lambda: True)
    monkeypatch.setattr(runtime.httpx, 'get', lambda *a, **kw: httpx.Response(200, json={'app':'methodes'}))
    monkeypatch.setattr(runtime, 'launch_independent', lambda _: pytest.fail('Existing server must be reused'))
    runtime.ensure_server(8765, tmp_path)
    monkeypatch.setattr(runtime.httpx, 'get', lambda *a, **kw: (_ for _ in ()).throw(httpx.ConnectError('offline')))
    with pytest.raises(RuntimeError, match='being updated'):
        runtime.ensure_server(8765, tmp_path)


@pytest.mark.parametrize('own_run', [True, False])
@pytest.mark.skipif(sys.platform != 'win32', reason='Windows legacy startup migration')
def test_healthy_migration_reconnects_once_and_only_retires_own_startup(tmp_path, monkeypatch, own_run):
    import sys
    from contextlib import nullcontext
    from types import SimpleNamespace
    from skills import installation
    old = tmp_path / 'old'; new = tmp_path / 'new'
    store = Store(tmp_path / 'library'); store.set_setting('installation_root',str(old))
    monkeypatch.setattr(installation, 'root_path', lambda: new)
    monkeypatch.delenv('CYI_SANDBOX', raising=False)
    calls=[]; removed=[]
    monkeypatch.setattr(installation, 'reconnect_existing', lambda value: calls.append(value))
    registry=SimpleNamespace(HKEY_CURRENT_USER=1, KEY_READ=1, KEY_SET_VALUE=2,
        OpenKey=lambda *a: nullcontext(1),
        QueryValueEx=lambda *a: ('"'+str(old if own_run else tmp_path/'other')+'/CyAICodex.exe" --no-open',1),
        DeleteValue=lambda *a: removed.append(a))
    # Build the command using platform path conventions, as the real Run writer does.
    registry.QueryValueEx=lambda *a: ('"'+str((old if own_run else tmp_path/'other')/'CyAICodex.exe')+'" --no-open',1)
    monkeypatch.setitem(sys.modules,'winreg',registry)
    installation.complete_managed_startup(store)
    installation.complete_managed_startup(store)
    assert len(calls)==1 and len(removed)==int(own_run)
    assert store.setting('previous_install_root')==str(old)
    assert store.setting('installation_root')==str(new)
