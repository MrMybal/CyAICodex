"""Preserve Ubuntu/Debian copyright notices for bundled system libraries."""
from pathlib import Path
import shutil
import subprocess
import sys

root=Path(sys.argv[1]).resolve(strict=True)
out=root/'licenses/Linux';out.mkdir(parents=True,exist_ok=True)
catalog={}
for line in subprocess.check_output(['/sbin/ldconfig','-p'],text=True).splitlines():
    if ' => ' not in line:continue
    path=Path(line.split(' => ',1)[1].strip())
    if path.is_file():catalog[path.name]=path;catalog[path.resolve().name]=path
owners={'python3-gi'}
for path in (root/'_internal').rglob('*.so*'):
    source=catalog.get(path.name)
    if source is None:continue
    candidates=[str(source),str(source.resolve())]
    if str(source).startswith('/lib/'):candidates.append('/usr'+str(source))
    if str(source).startswith('/usr/lib/'):candidates.append(str(source)[4:])
    result=subprocess.run(['dpkg-query','-S',*dict.fromkeys(candidates)],capture_output=True,text=True)
    for line in result.stdout.splitlines():
        if ': ' in line:owners.add(line.split(': ',1)[0].split(':',1)[0])
copied=[]
for owner in sorted(owners):
    notice=Path('/usr/share/doc')/owner/'copyright'
    if notice.is_file():shutil.copyfile(notice,out/(owner+'.copyright.txt'));copied.append(owner)
common=out/'common-licenses';common.mkdir(exist_ok=True)
for name in ('Apache-2.0','BSD','CC0-1.0','GPL-2','GPL-3','LGPL-2','LGPL-2.1','LGPL-3'):
    path=Path('/usr/share/common-licenses')/name
    if path.is_file():shutil.copyfile(path,common/name)
(out/'README.txt').write_text('Bundled Linux system components retain their upstream licenses.\nThese notices come from the Ubuntu build packages; source packages are available through https://archive.ubuntu.com/ubuntu/ and https://packages.ubuntu.com/.\nPython package notices are also retained in the bundled distribution metadata.\n\n'+ '\n'.join(copied)+'\n')
print('Bundled Linux notices:',len(copied),'system packages')
