"""Make the Linux onedir payload compatible with CyInstaller's regular-file ZIPs.

PyInstaller puts library aliases in the output as symlinks. CyInstaller rejects
symlink entries; keep each alias at its original path as a regular file instead.
Only links to regular files inside this freshly built payload are accepted.
"""
from pathlib import Path
import shutil
import sys

root = Path(sys.argv[1]).resolve(strict=True)
links = [(path, path.resolve(strict=True)) for path in root.rglob('*') if path.is_symlink()]
for path, target in links:
    if not target.is_relative_to(root) or not target.is_file():
        raise SystemExit(f'Unsupported payload link: {path}')
for path, target in links:
    path.unlink()
    shutil.copy2(target, path)
print(f'Materialized {len(links)} bundled library aliases.')
