"""Exercise real CyInstaller startup rollback/keep buttons in an isolated X11 fixture."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import time

import httpx
from PIL import ImageGrab


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--first',type=Path,required=True)
    p.add_argument('--next',type=Path,required=True)
    p.add_argument('--work',type=Path,required=True)
    p.add_argument('--port',type=int,default=19767)
    a=p.parse_args();root=Path(__file__).resolve().parents[1];work=a.work.resolve()
    if not work.is_relative_to(root/'test-results') or work.exists():p.error('Use a new directory below test-results')
    work.mkdir(parents=True);releases=work/'releases/MrMybal/CyAICodex'
    for source in (a.first,a.next):
        version=json.loads((source/'update.json').read_text())['version']
        shutil.copytree(source,releases/('v'+version))
    env={**os.environ,'CYI_SANDBOX':str(work/'sandbox'),'CYI_RELEASES_DIR':str(work/'releases')}
    install=work/'sandbox/home/.local/opt/CyAICodex'
    state=work/'sandbox/home/.local/share/cyinstaller/apps/mrmybal.cyaicodex'
    app=install/'CyAICodex';cli=install/'_cyinstall/cyinstall'
    evidence=[]
    def check(ok,label):
        if not ok:raise AssertionError(label)
        evidence.append(label);print('PASS '+label,flush=True)
        (work/'report.json').write_text(json.dumps(evidence,indent=2))
    def run(exe,*args):
        with (work/'commands.log').open('ab') as output:
            subprocess.run([str(exe),*args],env=env,cwd=exe.parent,stdout=output,stderr=subprocess.STDOUT,check=True,timeout=180)
    def engine(*args):run(cli,'--json',*args)
    def start():return subprocess.Popen([str(app),'--headless','--no-open','--port',str(a.port)],env=env)
    def healthy(version):
        end=time.monotonic()+60
        while time.monotonic()<end:
            try:
                with httpx.Client(trust_env=False,timeout=1) as c:
                    if c.get(f'http://127.0.0.1:{a.port}/health').json().get('version')==version and not (state/'startup.json').exists():return True
            except httpx.HTTPError:pass
            time.sleep(.2)
        return False
    def window():
        result=subprocess.run(['xdotool','search','--onlyvisible','--name','Startup check - CyAICodex'],capture_output=True,text=True)
        return result.stdout.splitlines()[0] if result.returncode==0 else None
    setup=a.first.resolve()/'CyAICodex-0.10.0-linux-x64-setup.run';setup.chmod(0o755)
    run(setup,'--silent');proc=start()
    try:
        check(healthy('0.10.0'),'Recovery fixture starts the signed installed application')
        for choice,expected in [('rollback','0.10.0'),('keep','0.10.1')]:
            engine('update','--apply')
            for _ in range(3):engine('startup')
            dialog_owner=start()
            check(dialog_owner.wait(timeout=30)==0,'Code 103 hands off normally to the '+choice+' dialog')
            deadline=time.monotonic()+30
            while not window() and time.monotonic()<deadline:time.sleep(.2)
            win=window();check(bool(win),'Real startup recovery window is visible for '+choice)
            time.sleep(.5)
            ImageGrab.grab(xdisplay=os.environ['DISPLAY']).save(work/(choice+'.png'))
            geometry=subprocess.check_output(['xdotool','getwindowgeometry','--shell',win],text=True)
            size=dict(line.split('=',1) for line in geometry.splitlines() if '=' in line)
            x=int(size['WIDTH'])-(190 if choice=='rollback' else 70);y=int(size['HEIGHT'])-20
            subprocess.run(['xdotool','mousemove','--window',win,str(x),str(y),'click','1'],check=True)
            check(healthy(expected),'Actual '+choice+' button relaunches native Linux '+expected+' and confirms startup')
            if window():subprocess.run(['xdotool','windowclose',window()],check=True)
            run(app,'--stop','--port',str(a.port))
        engine('uninstall')
        check(not app.exists(),'Recovery fixture uninstalls cleanly')
    finally:
        if app.exists():run(app,'--stop','--port',str(a.port))
        proc.wait(timeout=40)


if __name__=='__main__':main()
