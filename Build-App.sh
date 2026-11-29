#!/bin/sh
# Native Linux build. Build on the oldest supported distribution, not on Windows.
set -eu
cd -- "$(dirname -- "$0")"
if [ "$(uname -s)" != Linux ] || [ "$(uname -m)" != x86_64 ]; then
    echo 'This build script targets native Linux x64.' >&2; exit 1
fi
python=${PYTHON:-python3}
if [ ! -x .venv-linux/bin/python ]; then
    "$python" -m venv --system-site-packages .venv-linux
fi
.venv-linux/bin/python -m pip install -r requirements.lock.txt 'pyinstaller==6.22.3'
if [ "${SKIP_DOCUMENTATION_BUILD:-0}" != 1 ]; then
    npm ci --prefix .CyDocBuild
    npm --prefix .CyDocBuild run build
fi
test -f Documentation/Documentation.html || { echo 'Build the bundled manual first.' >&2; exit 1; }
.venv-linux/bin/python -m PyInstaller --noconfirm packaging/cyaicodex.spec
.venv-linux/bin/python packaging/materialize_libraries.py dist/CyAICodex
.venv-linux/bin/python packaging/linux_notices.py dist/CyAICodex
mkdir -p dist/CyAICodex/licenses/CyInstaller/patches
cp .cyinstaller/patches/* dist/CyAICodex/licenses/CyInstaller/patches/
echo 'Linux application: dist/CyAICodex/CyAICodex (keep its complete folder).'
