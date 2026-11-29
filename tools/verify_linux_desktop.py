"""Opt-in desktop checks for an installed Linux fixture; needs Playwright and X11."""
import argparse
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import time

import httpx
from PIL import ImageGrab
from playwright.sync_api import sync_playwright, expect


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--install', type=Path, required=True)
    p.add_argument('--work', type=Path, required=True)
    p.add_argument('--port', type=int, default=19766)
    a = p.parse_args()
    a.work.mkdir(parents=True, exist_ok=True)
    record = json.loads((a.install/'_cyinstall/app-install.json').read_text())
    data = Path(record['paths']['data'])
    capture = a.work/'opened-url.txt'
    # Record the OS opener boundary; the local URL is rendered separately below.
    # A minimal VM may have no real default browser or a terminal MIME handler.
    browser = a.work/'xdg-open'
    browser.write_text('#!/bin/sh\nprintf "%s" "$1" > '+__import__('shlex').quote(str(capture))+'\n')
    browser.chmod(0o700)
    env = {**os.environ, 'PATH':str(a.work)+os.pathsep+os.environ['PATH'], 'PYSTRAY_BACKEND':'xorg'}
    app = a.install/'CyAICodex'
    proc = subprocess.Popen([str(app),'--no-open','--port',str(a.port)],env=env)
    evidence=[]
    def check(ok, label):
        if not ok: raise AssertionError(label)
        evidence.append(label); print('PASS '+label,flush=True)
        (a.work/'report.json').write_text(json.dumps(evidence,indent=2))
    base=f'http://127.0.0.1:{a.port}'
    client=httpx.Client(base_url=base,trust_env=False)
    def wait_for(predicate, seconds=60):
        deadline=time.monotonic()+seconds
        while time.monotonic()<deadline:
            try:
                if predicate(): return True
            except (httpx.HTTPError, OSError): pass
            time.sleep(.2)
        return False
    try:
        check(wait_for(lambda:client.get('/health').json().get('tray')), 'Installed X11 notification icon is active')
        with sqlite3.connect(data/'skills.sqlite3') as db:
            token=db.execute("select value from settings where key='admin_token'").fetchone()[0]
        client.post('/api/session',json={'token':token}).raise_for_status()
        client.put('/api/language',json={'language':'en'}).raise_for_status()
        with sync_playwright() as pw:
            context=pw.chromium.launch(headless=True).new_context(viewport={'width':1440,'height':1000})
            page=context.new_page(); errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto(base+'/#token='+token)
            expect(page.locator('#method-count')).not_to_have_text('—')
            page.screenshot(path=str(a.work/'app-en.png'),full_page=True)
            check(page.locator('html').get_attribute('lang')=='en', 'Packaged English application renders in Linux Chromium')
            page.locator('#ui-language').select_option('fr')
            expect(page.locator('html')).to_have_attribute('lang','fr')
            page.screenshot(path=str(a.work/'app-fr.png'),full_page=True)
            check(page.locator('html').get_attribute('lang')=='fr', 'Language selection renders the French application')
            page.locator('#search').focus()
            page.keyboard.press('F1')
            check(wait_for(lambda:capture.exists() and '#/fr/skills' in capture.read_text()), 'F1 dispatches the correct local CyDoc page to the desktop opener fixture')
            page.locator('.nav[data-page="connections"]').click()
            page.locator('#windows-startup').focus()
            page.keyboard.press('F1')
            check(wait_for(lambda:'#/fr/linux' in capture.read_text()), 'Login startup contextual help opens the Linux chapter')
            manual=context.new_page(); remote=[]
            manual.on('request',lambda r:remote.append(r.url) if r.url.startswith(('http:','https:')) else None)
            manual.on('pageerror',lambda e:errors.append(str(e)))
            uri=(a.install/'Documentation/Documentation.html').as_uri()
            for lang in ('en','fr'):
                manual.goto(uri+'#/'+lang+'/linux')
                manual.locator('#content').wait_for()
                check('Secret Service' in manual.locator('body').inner_text(), 'Local '+lang+' Linux manual renders without a web server')
                manual.screenshot(path=str(a.work/('manual-'+lang+'.png')),full_page=True)
                manual.goto(uri+'#/'+lang+'/skills/illustration?media=skills-illustration')
                figure=manual.locator('[data-cydoc-id="skills-illustration"]')
                figure.wait_for()
                check(figure.locator('img').evaluate('(e)=>e.complete && e.naturalWidth>0'), 'Local '+lang+' manual image loads from the installed resources')
            check(not remote and not errors, 'Manual uses no HTTP/CDN requests and the interface has no JavaScript errors')
            context.browser.close()
        # Exercise the app's update entry point and the actual Later button.
        check(client.post('/api/updates/install',json={}).json().get('status')=='window', 'App opens the installed graphical update window')
        def update_window():
            r=subprocess.run(['xdotool','search','--onlyvisible','--name','(Update|Mise.*jour) - CyAICodex'],capture_output=True,text=True)
            return r.stdout.splitlines()[0] if r.returncode==0 else None
        check(wait_for(update_window), 'Native CyInstaller update window is visible')
        window=update_window()
        time.sleep(2)
        ImageGrab.grab(xdisplay=os.environ['DISPLAY']).save(a.work/'update-offer.png')
        geom=subprocess.check_output(['xdotool','getwindowgeometry','--shell',window],text=True)
        size=dict(line.split('=',1) for line in geom.splitlines() if '=' in line)
        subprocess.run(['xdotool','mousemove','--window',window,str(int(size['WIDTH'])-70),str(int(size['HEIGHT'])-20),'click','1'],check=True)
        check(wait_for(lambda:not update_window()) and proc.poll() is None and client.get('/health').status_code==200,
              'Actual Later click closes the updater and keeps the same application running')
    finally:
        subprocess.run([str(app),'--stop','--port',str(a.port)],env=env,timeout=40)
        proc.wait(timeout=40); client.close()


if __name__=='__main__': main()
