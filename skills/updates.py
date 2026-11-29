"""UI state for CyInstaller; version selection and application belong to the engine."""
import threading
from . import __version__
from .cyinstaller import CyInstaller, EngineError, RELEASES
from .i18n import language


class Updater:
    def __init__(self, store, port=8765, engine=None):
        self.store = store
        self.engine = engine or CyInstaller(relaunch_args=['--no-open', '--port', str(port), '--data-dir', str(store.folder.resolve())])
        self.lock = threading.RLock()
        self.preferences = self.result = self.error = None
        self.status, self.message = 'idle', ''

    def settings(self):
        if self.engine.mode != 'managed':
            return {'automatic': False, 'channel': 'stable', 'auto_download': False}
        if self.preferences is not None:
            return self.preferences
        with self.lock:
            if self.preferences is None:
                self.engine.validate()
                if self.store.setting('cyinstaller_preferences_migrated') != 'true':
                    old = self.store.setting('updates_automatic')
                    if old in ('true', 'false'):
                        self.engine.configure({'automatic': old == 'true'})
                    self.store.set_setting('cyinstaller_preferences_migrated', 'true')
                self.preferences = self.engine.settings()
            return self.preferences

    def configure(self, body):
        with self.lock:
            self.preferences = self.engine.configure(body)
            self.status, self.message, self.error, self.result = 'idle', '', None, None
        return self.snapshot()

    def snapshot(self):
        mode = self.engine.mode
        try:
            prefs = self.settings()
            if self.status == 'window' and not self.engine.window_active():
                self.status = 'idle'
                self.preferences = self.engine.settings()
                prefs = self.preferences
        except EngineError as exc:
            self._failed(exc)
            prefs = {'automatic': False, 'channel': 'stable', 'auto_download': False}
            if exc.code == 11:
                mode = 'repair'
        result = self.result or {}
        return {**prefs, 'current_version': __version__, 'repository': 'MrMybal/CyAICodex',
                'release_url': RELEASES, 'mode': mode,
                'status': self.status if mode == 'managed' else mode,
                'message': self.message, 'engine_code': self.error.code if self.error else result.get('code'),
                'engine_result': self.error.result if self.error else self.result,
                'latest_version': result.get('latest_version'), 'offline': result.get('offline', False),
                'available': result.get('code') in (100, 102), 'install_supported': mode == 'managed'}

    def _failed(self, exc):
        self.error, self.result = exc, None
        self.status, self.message = 'error', str(exc)

    def check(self, automatic=False):
        if self.engine.mode != 'managed' or not self.lock.acquire(blocking=False):
            return self.snapshot()
        try:
            self.settings()
            if self.engine.window_active():
                self.status = 'window'
                return self.snapshot()
            self.status, self.message, self.error = 'checking', '', None
            self.result = self.engine.check(automatic)
            code = self.result['code']
            if code in (100, 102):
                self.status = 'ready' if code == 102 else 'available'
            elif self.result['status'] == 'up_to_date':
                self.status = 'cached' if self.result.get('offline') else 'current'
            else:
                self.status = 'idle'
        except EngineError as exc:
            self._failed(exc)
        finally:
            self.lock.release()
        return self.snapshot()

    def install(self):
        if not self.lock.acquire(blocking=False):
            raise ValueError('A CyInstaller operation is already running.')
        try:
            self.engine.validate()
            self.engine.open_window(lang=language(self.store))
            self.status, self.message, self.error = 'window', '', None
        except EngineError as exc:
            self._failed(exc)
            raise
        finally:
            self.lock.release()
        return self.snapshot()
