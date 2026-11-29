"""Shared per-user login startup setting for the tray and local UI."""
import os
import subprocess
import sys
from pathlib import Path

RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
VALUE_NAME = "Methode"
ROOT = Path(sys.executable).parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parent.parent


def startup_enabled(engine=None):
    from .cyinstaller import CyInstaller, installation_record
    engine = engine or CyInstaller()
    if engine.mode == 'managed':
        return bool(installation_record(engine.root)['options'].get('start_with_windows', False))
    if os.name != 'nt':
        path = autostart_path()
        return path.is_file() and 'X-CyAICodex-Managed=true' in path.read_text(encoding='utf-8') and 'Hidden=true' not in path.read_text(encoding='utf-8')
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY) as key:
            value, _ = winreg.QueryValueEx(key, VALUE_NAME)
        return bool(value)
    except FileNotFoundError:
        return False


def startup_command(port=8765, data_dir=None):
    if getattr(sys, "frozen", False):
        args = [sys.executable]
    else:
        interpreter = str(Path(sys.executable).with_name("pythonw.exe")) if os.name == "nt" else sys.executable
        args = [interpreter, str(ROOT / "run.py")]
    args.extend(["--no-open", "--port", str(port), "--data-dir", str(Path(data_dir or ROOT / "data").resolve())])
    return subprocess.list2cmdline(args) if os.name == "nt" else desktop_exec(args)


def set_startup(enabled, port=8765, data_dir=None, engine=None):
    from .cyinstaller import CyInstaller
    engine = engine or CyInstaller()
    if engine.mode == 'managed':
        return engine.set_startup(enabled, port, data_dir)
    if engine.production and engine.mode == 'repair':
        engine.require_managed()
    if os.name != 'nt':
        path = autostart_path()
        if path.exists() and 'X-CyAICodex-Managed=true' not in path.read_text(encoding='utf-8'):
            raise ValueError('An unrelated startup entry already exists. It has been preserved.')
        if enabled:
            path.parent.mkdir(parents=True, exist_ok=True)
            content = '[Desktop Entry]\nType=Application\nName=CyAICodex\nExec=' + startup_command(port, data_dir) + '\nTerminal=false\nX-CyAICodex-Managed=true\n'
            path.write_text(content, encoding='utf-8')
            path.chmod(0o600)
        elif path.exists():
            path.unlink()
        return startup_enabled(engine)
    import winreg
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, RUN_KEY) as key:
        if enabled:
            winreg.SetValueEx(key, VALUE_NAME, 0, winreg.REG_SZ, startup_command(port, data_dir))
        else:
            try:
                winreg.DeleteValue(key, VALUE_NAME)
            except FileNotFoundError:
                pass
    return startup_enabled()


def autostart_path():
    return Path(os.environ.get('XDG_CONFIG_HOME', Path.home() / '.config')) / 'autostart/cyaicodex.desktop'


def desktop_exec(args):
    return ' '.join('"' + str(value).replace('\\','\\\\').replace('"','\\"').replace('`','\\`').replace('$','\\$').replace('%','%%') + '"' for value in args)
