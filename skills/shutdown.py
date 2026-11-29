"""Handle the installer's graceful WM_CLOSE or POSIX termination request."""
import os
import signal
import threading


class ShutdownWindow:
    def __init__(self, request_close):
        self.request_close = request_close
        self.ready = threading.Event()
        self.error = None
        self.hwnd = None
        self.thread = None

    def __enter__(self):
        if os.name == 'nt':
            self.thread = threading.Thread(target=self._run, name='installer-close', daemon=True)
            self.thread.start()
            if not self.ready.wait(10):
                raise RuntimeError('Windows shutdown handler did not start.')
            if self.error:
                raise RuntimeError('Windows shutdown handler could not start.') from self.error
        else:
            self.previous_signals = {signum: signal.getsignal(signum) for signum in (signal.SIGTERM, signal.SIGINT)}
            for signum in self.previous_signals:
                signal.signal(signum, lambda *args: self.request_close())
        return self

    def _run(self):
        import win32api
        import win32con
        import win32gui

        def procedure(hwnd, message, wparam, lparam):
            if message == win32con.WM_CLOSE:
                self.request_close()
                return 0
            if message == win32con.WM_APP + 1:
                win32gui.DestroyWindow(hwnd)
                return 0
            if message == win32con.WM_DESTROY:
                win32gui.PostQuitMessage(0)
                return 0
            return win32gui.DefWindowProc(hwnd, message, wparam, lparam)

        atom = None
        try:
            cls = win32gui.WNDCLASS()
            cls.hInstance = win32api.GetModuleHandle(None)
            cls.lpszClassName = 'CyAICodex.NormalClose.' + str(os.getpid())
            cls.lpfnWndProc = procedure
            atom = win32gui.RegisterClass(cls)
            # A top-level (not HWND_MESSAGE) hidden window is visible to EnumWindows.
            self.hwnd = win32gui.CreateWindow(atom, 'CyAICodex', win32con.WS_POPUP,
                                              0, 0, 0, 0, 0, 0, cls.hInstance, None)
            self.ready.set()
            win32gui.PumpMessages()
        except Exception as exc:
            self.error = exc
            self.ready.set()
        finally:
            self.hwnd = None
            if atom:
                win32gui.UnregisterClass(atom, win32api.GetModuleHandle(None))

    def __exit__(self, *args):
        for signum, handler in getattr(self, 'previous_signals', {}).items():
            signal.signal(signum, handler)
        if self.hwnd:
            import win32con
            import win32gui
            win32gui.PostMessage(self.hwnd, win32con.WM_APP + 1, 0, 0)
        if self.thread:
            self.thread.join(timeout=5)
