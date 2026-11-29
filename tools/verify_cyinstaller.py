"""Opt-in native acceptance against two real, signed application releases.

Run with the repository venv. All writes/installations use a NEW test-results
directory and CYI_SANDBOX. No production library, clients or installation is used.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import threading
import queue
import time

import httpx

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from skills.cyinstaller import APP_ID
from skills.store import Store, Method


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--first', type=Path, required=True, help='First signed release directory')
    parser.add_argument('--next', type=Path, required=True, help='Next signed release directory, with --previous history')
    parser.add_argument('--work', type=Path, required=True, help='NEW empty directory below test-results')
    parser.add_argument('--port', type=int, default=19765)
    parser.add_argument('--window', action='store_true', help='Pause after opening CyInstaller to test Later manually')
    args = parser.parse_args()
    work = args.work.resolve()
    if not work.is_relative_to(ROOT / 'test-results') or work.exists():
        parser.error('--work must be a new directory below this checkout/test-results')
    work.mkdir(parents=True)
    releases = work / 'releases' / 'MrMybal' / 'CyAICodex'
    versions = []
    for source in (args.first, args.next):
        update = json.loads((source / 'update.json').read_text(encoding='utf-8'))
        version = update['version']
        versions.append(version)
        shutil.copytree(source, releases / ('v' + version))
    first, latest = versions
    env = {**os.environ, 'CYI_SANDBOX': str(work / 'sandbox'), 'CYI_RELEASES_DIR': str(work / 'releases')}
    env.pop('CYAICODEX_MCP_TOKEN', None)
    windows = sys.platform == 'win32'
    home = work / 'sandbox' / 'home'
    local = work / 'sandbox' / 'LocalAppData' if windows else home / '.local/share'
    install = (local / 'Programs' if windows else home / '.local/opt') / 'CyAICodex'
    data = local / 'CyAICodex' / 'data'
    state = local / ('CyInstaller' if windows else 'cyinstaller') / 'apps' / APP_ID
    suffix = '.exe' if windows else ''
    cli = install / '_cyinstall' / ('cyinstall' + suffix)
    app = install / ('CyAICodex' + suffix)
    startup = work / 'sandbox/StartMenu/Startup/CyAICodex.lnk' if windows else home / '.config/autostart/CyAICodex.desktop'
    evidence = []
    setup_count = 0
    command_count = 0

    def check(condition, label):
        if not condition:
            raise AssertionError(label)
        evidence.append(label)
        print('PASS ' + label, flush=True)
        (work / 'report.json').write_text(json.dumps(evidence, indent=2), encoding='utf-8')

    def run(exe, *arguments, accepted=(0,), timeout=180):
        nonlocal setup_count, command_count
        if exe.name.endswith(('-setup.exe', '-setup.run')):
            setup_count += 1
            arguments = (*arguments, '--log', str(work / f'setup-{setup_count}.log'))
        command_count += 1
        output_file = work / f'command-{command_count:03d}.log'
        # The engine's detached relaunch can inherit a standard handle. A pipe
        # would keep communicate() waiting for the restarted server to exit.
        with output_file.open('wb') as output:
            result = subprocess.run([str(exe), *arguments], env=env, cwd=exe.parent,
                                    stdout=output, stderr=subprocess.STDOUT, timeout=timeout)
        result.stdout = output_file.read_text(encoding='utf-8', errors='replace')
        result.stderr = ''
        events = []
        for line in result.stdout.splitlines():
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if isinstance(event, dict) and event.get('type') == 'result':
                events.append(event)
        (work / 'commands.log').open('a', encoding='utf-8').write(
            str(exe.name) + ' ' + ' '.join(arguments) + '\n' + result.stdout + result.stderr + '\n')
        if result.returncode not in accepted:
            raise AssertionError(f'{exe.name} {arguments}: code {result.returncode}\n{result.stdout}\n{result.stderr}')
        return events[-1] if events else {'code': result.returncode}

    def engine(*arguments, accepted=(0,)):
        return run(cli, '--json', '--no-elevate', '--scope', 'user', *arguments, accepted=accepted)

    def receipt():
        return json.loads((state / 'receipt.json').read_text(encoding='utf-8'))

    base = f'http://127.0.0.1:{args.port}'
    client = httpx.Client(base_url=base, trust_env=False, timeout=150)
    process = None
    bridge = None

    def healthy(version):
        deadline = time.monotonic() + 90
        while time.monotonic() < deadline:
            try:
                health = client.get('/health', timeout=2)
                if health.status_code == 200 and health.json().get('version') == version:
                    # Confirmation happens after /health starts serving.
                    log = data / 'cyaicodex.log'
                    if log.exists():
                        text = log.read_text(encoding='utf-8')
                        if text.rfind('CyInstaller startup confirmed') > text.rfind('INFO CyAICodex ' + version + ' —') and not (state / 'startup.json').exists():
                            return True
            except httpx.HTTPError:
                pass
            time.sleep(.2)
        return False

    def start():
        return subprocess.Popen([str(app), '--headless', '--no-open', '--port', str(args.port)], env=env,
                                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def stop():
        if app.is_file():
            run(app, '--stop', '--port', str(args.port))

    try:
        # Install via the real offline setup, then uninstall without any personal library.
        platform = 'win-x64' if windows else 'linux-x64'
        setup = releases / ('v' + first) / f'CyAICodex-{first}-{platform}-setup{suffix if windows else ".run"}'
        if not windows: setup.chmod(0o755)
        run(setup, '--silent')
        check(receipt()['version'] == first and (install / 'Documentation' / 'Documentation.html').is_file(),
              'Fresh offline setup installs application, engine, receipt and bundled manual')
        engine('uninstall')
        deadline = time.monotonic() + 20
        while install.exists() and time.monotonic() < deadline:
            time.sleep(.2)
        check(not app.exists() and data.exists(), 'Default uninstall preserves the data folder')

        # A realistic legacy library: SQLite, preference, scope and image bytes.
        old_root = local / 'Programs' / 'Legacy CyAICodex fixture'
        old_root.mkdir(parents=True)
        (old_root / 'occupied.txt').write_text('Legacy program: retain until healthy migration', encoding='utf-8')
        store = Store(data)
        skill = store.save(Method(title='Migration acceptance', content='Keep this private fixture intact.'))
        store.set_setting('ui_language', 'fr')
        store.set_setting('updates_automatic', 'false')
        store.set_setting('installation_root', str(old_root))
        image = data / 'images' / 'acceptance.png'
        image.parent.mkdir(exist_ok=True)
        from PIL import Image
        Image.new('RGBA', (4, 4), (30, 100, 80, 255)).save(image)
        digest = hashlib.sha256(image.read_bytes()).hexdigest()
        # Occupied legacy destinations are rejected before anything is removed.
        failure = run(setup, '--silent', '--dir', str(old_root), accepted=tuple(range(1, 20)))
        check((old_root / 'occupied.txt').exists(), 'Occupied legacy program target rejected without deleting it')
        run(setup, '--silent')
        check(Store(data).get(skill['id'])['content'] == skill['content'] and Store(data).setting('ui_language') == 'fr'
              and hashlib.sha256(image.read_bytes()).hexdigest() == digest,
              'Migration keeps Skills, images, preferences and original legacy folder')
        check(Path(json.loads((install / '_cyinstall' / 'app-install.json').read_text())['paths']['data']) == data,
              'Runtime data path comes from the real engine registration')
        process = start()
        check(healthy(first), 'Installed application starts its local server and confirms healthy startup')
        check(client.post('/api/session', json={'token':Store(data).setting('admin_token')}).status_code == 200,
              'Administration session remains usable after migration')
        check(client.get('/health').json().get('packaged') is True,
              'Server runs the packaged executable with its bundled Python runtime')
        project = client.post('/api/groups/projects', json={'name':'Native acceptance scope'}).json()
        saved = client.post('/api/methods', json={'method':{
            'title':'Native scoped skill', 'content':'Verify the native Linux distribution.',
            'scope':'project', 'scope_id':project['id']}}).json()
        scoped = client.get('/api/methods', params={'q':'native','project_id':project['id'],'include_global':False}).json()
        check(saved['id'] in [row['id'] for row in scoped['items']],
              'Installed API creates and searches a project-scoped Skill')
        from skills.images import ImageLibrary, ImageDescription
        reference = ImageLibrary(Store(data)).add(image.read_bytes(), ImageDescription(title='Native reference', description='Preserve transparency.'))
        check(client.get('/api/images/'+reference['id']+'/file').content == image.read_bytes(),
              'Installed API serves the original image bytes from the retained library')
        check(client.put('/api/language',json={'language':'en'}).status_code == 200
              and client.get('/api/language').json()['language'] == 'en'
              and client.put('/api/language',json={'language':'fr'}).status_code == 200,
              'Installed interface can switch between English and French')
        if not windows:
            from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
            seen = []
            class LocalProvider(BaseHTTPRequestHandler):
                def do_GET(self):
                    seen.append(self.headers.get('Authorization'))
                    body = b'{"data":[{"id":"fixture-model"}]}'
                    self.send_response(200); self.send_header('Content-Type','application/json')
                    self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body)
                def log_message(self, *args): pass
            provider = ThreadingHTTPServer(('127.0.0.1',0),LocalProvider)
            threading.Thread(target=provider.serve_forever,daemon=True).start()
            try:
                fake_key = 'fixture-not-a-real-provider-key'
                response = client.put('/api/connectors/lmstudio',json={'url':f'http://127.0.0.1:{provider.server_port}/v1','key':fake_key})
                check(response.status_code == 200, 'Real Linux Secret Service accepts encrypted provider preferences')
                encrypted = Store(data).setting('lmstudio_key')
                response = client.get('/api/connectors/lmstudio/models')
                check(encrypted.startswith('secretservice:v1:') and fake_key not in encrypted
                      and response.json().get('models') == ['fixture-model'] and seen == ['Bearer '+fake_key],
                      'Packaged app decrypts through the real session keyring for a local provider request')
            finally:
                provider.shutdown(); provider.server_close()
        check(client.put('/api/startup', json={'enabled':True}).json()['enabled']
              and startup.exists()
              and '--port ' + str(args.port) in receipt()['options']['startup_arguments']
              and str(data) in receipt()['options']['startup_arguments'] and process.poll() is None,
              'Login startup uses engine-owned shortcut and preserves port/library without stopping the server')
        check(not client.put('/api/startup', json={'enabled':False}).json()['enabled']
              and not startup.exists(),
              'Disabling startup removes the engine-owned shortcut')
        connection = Store(data).new_connection('CyInstaller MCP acceptance')
        bridge = subprocess.Popen([str(app), '--mcp-stdio', '--port', str(args.port), '--data-dir', str(data)],
                                  env={**env,'CYAICODEX_MCP_TOKEN':connection['token']}, stdin=subprocess.PIPE,
                                  stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, encoding='utf-8')
        bridge.stdin.write(json.dumps({'jsonrpc':'2.0','id':1,'method':'initialize','params':{
            'protocolVersion':'2025-06-18','capabilities':{},'clientInfo':{'name':'CyInstaller acceptance','version':'1'}}})+'\n')
        bridge.stdin.flush()
        replies=queue.Queue()
        threading.Thread(target=lambda: replies.put(bridge.stdout.readline()), daemon=True).start()
        initialized=json.loads(replies.get(timeout=60))
        check('result' in initialized and bridge.poll() is None,
              'Installed stdio MCP bridge initializes against the retained library')
        response = client.post('/api/updates/check', json={}).json()
        check(response['available'] and response['engine_code'] == 100 and response['latest_version'] == latest,
              'Manual app update check delegates to installed engine and discovers next signed release')

        if args.window:
            check(client.post('/api/updates/install', json={}).json()['status'] == 'window',
                  'App opens the installed CyInstaller window without stopping the server')
            print('WAIT: choose Later in CyInstaller, then create ' + str(work / 'continue'), flush=True)
            deadline = time.monotonic() + 600
            while not (work / 'continue').exists() and time.monotonic() < deadline:
                time.sleep(.5)
            check((work / 'continue').exists() and healthy(first) and process.poll() is None,
                  'Later leaves the same application process and server running')

        # Tampering must not be treated as offline/up-to-date or bypass the publisher key.
        signature = releases / ('v' + latest) / 'update.json.sig'
        original = signature.read_bytes()
        try:
            signature.write_bytes(b'forged signature')
            failed = client.post('/api/updates/check', json={}).json()
            check(failed['status'] == 'error' and failed['engine_code'] == 4,
                  'Publisher signature tampering is rejected by the real engine and visible in the app')
        finally:
            signature.write_bytes(original)
        engine('check', accepted=(100,))
        offline = releases.with_name('CyAICodex-offline')
        releases.rename(offline)
        try:
            result = engine('check', accepted=(5, 100, 102))
            check(result['code'] == 5 or result.get('offline') is True,
                  'Offline check is an explicit error or labelled cached result')
        finally:
            offline.rename(releases)

        payload = releases / ('v' + latest) / f'CyAICodex-{latest}-{platform}.zip'
        original = payload.read_bytes()
        try:
            payload.write_bytes(original + b'tampered')
            result = engine('update', '--download-only', accepted=(4,))
            check(result['code'] == 4, 'Payload integrity failure prevents staging a tampered update')
        finally:
            payload.write_bytes(original)
        check(engine('update', '--download-only', accepted=(102,))['code'] == 102,
              'Retry after restoring payload stages the verified update')

        check(bridge.poll() is None, 'Idle MCP bridge stays connected during checks and verified preloading')

        if windows:
            import win32con
            import win32file
            lock = win32file.CreateFile(str(state / 'lock'), win32con.GENERIC_WRITE, 0, None,
                                        win32con.CREATE_ALWAYS, win32con.FILE_ATTRIBUTE_TEMPORARY | win32con.FILE_FLAG_DELETE_ON_CLOSE, None)
        else:
            import fcntl
            lock = (state / 'lock').open('a+')
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        try:
            check(engine('modify', '--set', 'desktop_shortcut=true', accepted=(10,))['code'] == 10,
                  'Concurrent engine operation returns locked code 10 without changing installation')
        finally:
            lock.Close() if windows else lock.close()
        if windows:
            held = win32file.CreateFile(str(app), win32con.GENERIC_READ, win32con.FILE_SHARE_READ, None,
                                   win32con.OPEN_EXISTING, win32con.FILE_ATTRIBUTE_NORMAL, None)
            try:
                failure = engine('update', '--apply', accepted=(1, 4, 7, 10, 17))
                check(failure['code'] != 0 and receipt()['version'] == first,
                  'Locked executable prevents replacement and retains the original receipt')
            finally:
                held.Close()
            check(bridge.wait(timeout=15) == 0, 'Normal server shutdown releases the idle MCP executable for replacement')
            process.wait(timeout=35)
            process = start()
            check(healthy(first), 'Application is usable after a locked-file update failure')
        # The CLI closes a running application itself; --wait-pid is for a caller
        # that already requested shutdown, as the engine UI does on acceptance.

        engine('update', '--apply', '--relaunch', '--relaunch-args',
               f'--headless --no-open --port {args.port}')
        if not windows:
            check(bridge.wait(timeout=15) == 0, 'SIGTERM server shutdown also closes the idle stdio MCP bridge')
        check(process.wait(timeout=35) == 0 and healthy(latest) and receipt()['version'] == latest,
              'Real engine update closes normally, replaces files and relaunches the next application version')
        check(f'CyInstaller relaunched from {first}' in (data / 'cyaicodex.log').read_text(encoding='utf-8'),
              'Relaunched application accepts and records the --cy-updated-from version')
        check(not (state / 'startup.json').exists(), 'Healthy relaunched server clears pending startup confirmation')
        stop()
        engine('rollback')
        check(receipt()['version'] == first, 'Rollback restores previous application version')
        engine('update', '--apply')
        for _ in range(3):
            engine('startup')
        check(engine('startup', accepted=(103,))['code'] == 103,
              'Repeated unconfirmed starts request rollback with code 103')
        engine('rollback')
        check(receipt()['version'] == first, 'Rollback after failed startup restores usable previous version')
        engine('confirm')
        process = subprocess.Popen([str(app), '--no-open', '--port', str(args.port)], env=env,
                                   stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        check(healthy(first) and client.get('/health', timeout=2).json().get('tray'), 'Rolled-back application starts successfully with the same library')
        check(Store(data).get(skill['id'])['content'] == skill['content'] and hashlib.sha256(image.read_bytes()).hexdigest() == digest,
              'Skills and image contents survive update, relaunch and rollback')
        stop()
        engine('uninstall')
        check(not app.exists() and Store(data).get(skill['id'])['content'] == skill['content'],
              'Final default uninstall preserves the migrated library')
    finally:
        if app.exists():
            stop()
        if bridge and bridge.poll() is None:
            bridge.terminate()  # Only the fixture-owned idle transport, on a failed test.
            bridge.wait(timeout=10)
        client.close()
    print(f'Acceptance completed: {len(evidence)} checks. Evidence: {work / "report.json"}', flush=True)


if __name__ == '__main__':
    main()
