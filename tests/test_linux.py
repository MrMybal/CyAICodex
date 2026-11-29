import json
import os
from pathlib import Path
import sys
from types import SimpleNamespace

import pytest

linux = pytest.mark.skipif(not sys.platform.startswith('linux'), reason='Linux runtime contract')


@linux
def test_instance_lock_retains_inode_and_rejects_stale_pid(tmp_path, monkeypatch):
    from skills.posix_runtime import Instance, owner, runtime_folder, stop_server
    monkeypatch.setenv('XDG_RUNTIME_DIR', str(tmp_path))
    first, second = Instance(29551), Instance(29551)
    assert first.owner and not second.owner
    assert owner(29551)['pid'] == os.getpid()
    path = runtime_folder() / '29551.lock'
    inode = path.stat().st_ino
    second.close()
    first.close()
    assert owner(29551) is None and path.stat().st_ino == inode
    third = Instance(29551)
    try:
        record = owner(29551)
        record['start'] = 'invalid-reused-pid'
        third.handle.seek(0); third.handle.truncate(); json.dump(record, third.handle); third.handle.flush()
        monkeypatch.setattr(os, 'kill', lambda *args: pytest.fail('Must not signal an unrelated/reused PID'))
        stop_server(29551)
    finally:
        third.close()


@linux
def test_user_autostart_quotes_arguments_and_preserves_unowned_entry(tmp_path, monkeypatch):
    from skills.startup import autostart_path, set_startup
    monkeypatch.setenv('XDG_CONFIG_HOME', str(tmp_path))
    engine = SimpleNamespace(mode='development', production=False)
    data = tmp_path / 'library with space % $ "'
    assert set_startup(True, 18991, data, engine)
    content = autostart_path().read_text()
    assert '18991' in content and '%%' in content and '\\$' in content and '\\"' in content
    assert 'Terminal=false' in content
    assert not set_startup(False, engine=engine)
    autostart_path().write_text('[Desktop Entry]\nName=Unrelated\n')
    with pytest.raises(ValueError): set_startup(True, engine=engine)
    assert 'Unrelated' in autostart_path().read_text()


@linux
def test_linux_executable_override_and_mcp_path(tmp_path, monkeypatch):
    from skills.local_clients import client_command
    from skills.mcp_setup import MCPSetup
    from skills.store import Store
    binary = tmp_path / 'native-client'
    binary.write_text('#!/bin/sh\nprintf test\n'); binary.chmod(0o700)
    store = Store(tmp_path / 'library'); store.set_setting('codex_path', str(binary))
    assert client_command('codex', store) == [str(binary)]
    binary.chmod(0o600)
    with pytest.raises(ValueError): client_command('codex', store)
    (tmp_path / 'CyAICodex').write_text('fixture')
    assert MCPSetup(store, 8765, tmp_path).launch_command()[0] == str(tmp_path / 'CyAICodex')


def test_frozen_external_environment_restores_system_libraries(monkeypatch):
    from skills.runtime import child_environment
    monkeypatch.setattr(sys, 'frozen', True, raising=False)
    monkeypatch.setattr(sys, 'platform', 'linux')
    env = {'LD_LIBRARY_PATH':'/app/_internal','LD_LIBRARY_PATH_ORIG':'/system/extra','KEEP':'value'}
    assert child_environment(env) == {'LD_LIBRARY_PATH':'/system/extra','KEEP':'value'}
    assert env['LD_LIBRARY_PATH'] == '/app/_internal'
    assert 'LD_LIBRARY_PATH' not in child_environment({'LD_LIBRARY_PATH':'/app/_internal'})


@linux
def test_linux_secret_service_encryption_and_failure(tmp_path, monkeypatch):
    from skills.secrets import protect_linux
    import keyring.backends.SecretService
    keys = {}
    backend = SimpleNamespace(get_password=lambda *args: keys.get(args), set_password=lambda *args: keys.update({args[:2]:args[2]}))
    monkeypatch.setattr(keyring.backends.SecretService, 'Keyring', lambda: backend)
    encrypted = protect_linux('fixture credential')
    assert 'fixture credential' not in encrypted and encrypted.startswith('secretservice:v1:')
    assert protect_linux(encrypted, True) == 'fixture credential'
    keys.clear()
    with pytest.raises(ValueError): protect_linux(encrypted, True)
    with pytest.raises(ValueError): protect_linux('Windows DPAPI value', True)


@linux
def test_browser_launch_does_not_expose_token_in_argv(tmp_path, monkeypatch):
    from skills import runtime
    monkeypatch.setenv('XDG_RUNTIME_DIR', str(tmp_path))
    monkeypatch.setattr('shutil.which', lambda _: '/usr/bin/xdg-open')
    launched=[]
    monkeypatch.setattr(runtime.subprocess, 'Popen', lambda args, **kwargs: launched.append(args))
    url='http://127.0.0.1:8765/#token=fixture-admin-token'
    runtime.open_url(url)
    assert 'fixture-admin-token' not in json.dumps(launched)
    page=Path(launched[0][1].removeprefix('file://'))
    assert page.stat().st_mode & 0o077 == 0 and 'fixture-admin-token' in page.read_text()
