"""Per-user Linux instance coordination without a shell or system-wide service."""
import fcntl
import json
import os
from pathlib import Path
import signal
import stat
import threading
import time


def runtime_folder():
    base = Path(os.environ.get('XDG_RUNTIME_DIR', '/tmp'))
    folder = base / ('cyaicodex' if 'XDG_RUNTIME_DIR' in os.environ else f'cyaicodex-{os.getuid()}')
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    info = folder.lstat()
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid() or stat.S_IMODE(info.st_mode) & 0o077:
        raise RuntimeError('CyAICodex runtime directory must be private to the current user.')
    return folder


def process_start(pid):
    try:
        folder = Path('/proc') / str(int(pid))
        if folder.stat().st_uid != os.getuid():
            return None
        return (folder / 'stat').read_text().rsplit(')', 1)[1].split()[19]
    except (OSError, ValueError, IndexError):
        return None


def open_lock(port, create=False):
    flags = os.O_RDWR | os.O_CLOEXEC | os.O_NOFOLLOW | (os.O_CREAT if create else 0)
    return os.fdopen(os.open(runtime_folder() / f'{port}.lock', flags, 0o600), 'r+', encoding='utf-8')


def owner(port):
    try:
        with open_lock(port) as handle:
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                record = json.load(handle)
                if record.get('app') == 'CyAICodex' and process_start(record['pid']) == record.get('start'):
                    return record
            else:
                fcntl.flock(handle, fcntl.LOCK_UN)
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return None


class Instance:
    def __init__(self, port):
        self.port = port
        self.handle = open_lock(port, create=True)
        self.event = threading.Event()
        try:
            fcntl.flock(self.handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self.owner = True
        except BlockingIOError:
            self.owner = False
        if self.owner:
            record = {'app': 'CyAICodex', 'pid': os.getpid(), 'start': process_start(os.getpid())}
            self.handle.seek(0)
            self.handle.truncate()
            json.dump(record, self.handle)
            self.handle.flush()

    def request_stop(self):
        self.event.set()

    def stopped(self):
        return self.event.is_set()

    def close(self):
        # Keep the inode: unlinking locks allows a second, independently locked inode.
        self.handle.close()


def stop_server(port):
    record = owner(port)
    if not record:
        return
    try:
        os.kill(record['pid'], signal.SIGTERM)
    except ProcessLookupError:
        return
    deadline = time.monotonic() + 30
    while time.monotonic() < deadline:
        if owner(port) != record:
            return
        time.sleep(.1)
    raise RuntimeError('CyAICodex is still finishing its requests. Try again shortly.')


def watch_bridge(port):
    record = owner(port)
    while record:
        if owner(port) != record:
            os._exit(0)
        time.sleep(.2)
