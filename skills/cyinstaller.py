"""Process boundary for CyInstaller protocol 1. The engine owns all update decisions."""
import json
import os
import re
import time
from pathlib import Path
import subprocess
import sys
import threading

APP_ID = 'mrmybal.cyaicodex'
RELEASES = 'https://github.com/MrMybal/CyAICodex/releases'


class EngineError(ValueError):
    def __init__(self, message, code=None, result=None):
        super().__init__(message)
        self.code, self.result = code, result


def installation_record(root):
    """Read engine-owned metadata; never create or repair it ourselves."""
    path = Path(root) / '_cyinstall' / 'app-install.json'
    if not path.exists():
        return None
    try:
        record = json.loads(path.read_text(encoding='utf-8'))
        if (record['schema_version'] != 1 or record['app_id'] != APP_ID or record['scope'] != 'user'
                or Path(record['install_dir']).resolve() != Path(root).resolve()
                or not Path(record['paths']['data']).is_absolute()):
            raise ValueError('Invalid installation identity or paths')
        return record
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise EngineError('CyInstaller installation metadata is invalid. Repair the installation.') from exc


class CyInstaller:
    def __init__(self, root=None, *, production=None, relaunch_args=()):
        if root is None:
            from .runtime import root_path
            root = root_path()
        self.root = Path(root).resolve()
        self.production = getattr(sys, 'frozen', False) if production is None else production
        self.directory = self.root / '_cyinstall'
        suffix = '.exe' if os.name == 'nt' else ''
        self.cli = self.directory / ('cyinstall' + suffix)
        self.ui = self.directory / ('cyinstall-ui' + suffix)
        self.lock = threading.RLock()
        self.window = None
        self.relaunch_args = list(relaunch_args)

    @property
    def mode(self):
        if not self.production:
            return 'development'
        try:
            record = installation_record(self.root)
        except EngineError:
            return 'repair'
        if record and self.cli.is_file() and self.ui.is_file():
            return 'managed'
        return 'repair' if self.directory.exists() else 'migration'

    def require_managed(self):
        if self.mode != 'managed':
            raise EngineError('Install or repair CyAICodex with the CyInstaller offline setup. '
                              'Development builds do not update themselves.')

    def run(self, *args, accepted=(0,), timeout=45):
        self.require_managed()
        from .runtime import child_environment
        with self.lock:
            try:
                completed = subprocess.run(
                    [str(self.cli), '--json', '--no-elevate', '--scope', 'user', *args],
                    cwd=self.directory, env=child_environment(), capture_output=True, text=True, encoding='utf-8',
                    errors='replace', timeout=timeout,
                    creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
            except subprocess.TimeoutExpired as exc:
                raise EngineError('CyInstaller did not finish in time. Try again after the current operation.') from exc
            except OSError as exc:
                raise EngineError('CyInstaller could not start. Repair the installation.') from exc
            result = None
            for line in completed.stdout.splitlines():
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                if isinstance(event, dict) and event.get('type') == 'result':
                    result = event
            if (result is None or result.get('v') != 1 or type(result.get('code')) is not int
                    or result['code'] != completed.returncode):
                raise EngineError('Invalid CyInstaller response. Repair or update the installer engine.', completed.returncode)
            if result['code'] not in accepted:
                raise EngineError(result.get('message') or 'CyInstaller operation failed.', result['code'], result)
            return result

    def validate(self):
        try:
            result = self.run('info', '--app', APP_ID)
        except EngineError as exc:
            if exc.code == 11:
                raise EngineError('CyInstaller registration is missing. Repair with the trusted offline setup.', 11, exc.result) from exc
            raise
        app = result.get('app', {})
        if app.get('app_id') != APP_ID or Path(app.get('install_dir', '')).resolve() != self.root:
            raise EngineError('CyInstaller receipt belongs to another installation. Repair this installation.')
        return result

    def startup(self):
        self.validate()
        result = self.run('startup', accepted=(0, 103))
        if result['code'] == 103:
            self.open_window('startup')
        return result

    def confirm(self):
        return self.run('confirm')

    def settings(self):
        return {name: self.run('config', 'get', key)['value'] for name, key in (
            ('automatic', 'auto_check'), ('channel', 'channel'), ('auto_download', 'auto_download'))}

    def configure(self, body):
        with self.lock:
            for name, key in (('automatic', 'auto_check'), ('channel', 'channel'), ('auto_download', 'auto_download')):
                if name in body:
                    value = body[name]
                    if (name == 'channel' and value not in ('stable', 'beta')) or (name != 'channel' and type(value) is not bool):
                        raise ValueError('Invalid update preference.')
                    self.run('config', 'set', key, str(value).lower())
            return self.settings()

    def check(self, automatic=False):
        self.validate()
        return self.run('check', *(['--auto'] if automatic else []), accepted=(0, 100, 102), timeout=120)

    def window_active(self):
        if self.window is None:
            return False
        if self.window.poll() is None:
            return True
        if os.name != 'nt':
            return False
        # The installed Windows UI relocates itself, so its original Popen handle
        # may already be closed while the real update window is still running.
        import pythoncom
        import win32com.client
        pythoncom.CoInitialize()
        try:
            service = win32com.client.GetObject('winmgmts:')
            pattern = re.compile(r'(?:^|\s)--wait-pid\s+"?' + str(os.getpid()) + r'"?(?:\s|$)')
            for process in service.ExecQuery("SELECT CommandLine FROM Win32_Process WHERE Name = 'cyinstall-ui.exe'"):
                line = process.CommandLine or ''
                if pattern.search(line) and APP_ID in line:
                    return True
            return time.monotonic() - self.window_started < 2
        except Exception as exc:
            raise EngineError('Cannot check the CyInstaller window. Close it before retrying.') from exc
        finally:
            pythoncom.CoUninitialize()

    def open_window(self, action='update', lang='en'):
        self.require_managed()
        with self.lock:
            if self.window_active():
                return
            args = [str(self.ui), action]
            if action == 'update':
                args.append('ui')
            args += ['--lang', lang, '--wait-pid', str(os.getpid()), '--relaunch']
            if self.relaunch_args:
                args += ['--relaunch-args', subprocess.list2cmdline(self.relaunch_args)]
            from .runtime import child_environment
            try:
                flags = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP if os.name == 'nt' else 0
                self.window_started = time.monotonic()
                self.window = subprocess.Popen(args, cwd=self.directory, env=child_environment(), stdin=subprocess.DEVNULL,
                                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                               creationflags=flags, start_new_session=os.name != 'nt')
            except OSError as exc:
                raise EngineError('CyInstaller window could not open. Repair the installation.') from exc

    def set_startup(self, enabled, port=8765, data_dir=None):
        self.validate()
        launch = ['--no-open', '--port', str(port), '--data-dir', str(data_dir or installation_record(self.root)['paths']['data'])]
        with self.lock:
            self.run('modify', '--set', 'start_with_windows=' + str(bool(enabled)).lower(),
                     '--set', 'startup_arguments=' + subprocess.list2cmdline(launch), timeout=90)
        return bool(installation_record(self.root)['options']['start_with_windows'])


def operation_active(root):
    """Gate new launches during an engine operation, without killing connected clients."""
    if installation_record(root) is None:
        return False
    sandbox = os.environ.get('CYI_SANDBOX')
    if os.name == 'nt':
        local = Path(sandbox) / 'LocalAppData' if sandbox else Path(os.environ['LOCALAPPDATA'])
        return (local / 'CyInstaller' / 'apps' / APP_ID / 'lock').exists()
    import fcntl
    local = Path(sandbox) / 'home/.local/share' if sandbox else Path(os.environ.get('XDG_DATA_HOME', Path.home() / '.local/share'))
    path = local / 'cyinstaller' / 'apps' / APP_ID / 'lock'
    try:
        with path.open('r+') as handle:
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                return True
            fcntl.flock(handle, fcntl.LOCK_UN)
    except FileNotFoundError:
        pass
    return False
