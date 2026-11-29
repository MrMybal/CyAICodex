#!/bin/sh
set -eu
cd -- "$(dirname -- "$0")"
: "${CYINSTALLER_ENGINE_DIR:?Set CYINSTALLER_ENGINE_DIR to the trusted Linux engine directory}"
: "${CYINSTALLER_SIGNING_KEY_PATH:?Set CYINSTALLER_SIGNING_KEY_PATH to the private key outside this checkout}"
engine=$(realpath "$CYINSTALLER_ENGINE_DIR/cyinstall")
key=$(realpath "$CYINSTALLER_SIGNING_KEY_PATH")
root=$(pwd -P)
case "$key" in "$root"/*) echo 'Keep the signing key outside the checkout.' >&2; exit 1 ;; esac
test -x "$(dirname -- "$engine")/cyinstall-ui"
if [ "${SKIP_APP_BUILD:-0}" != 1 ]; then ./Build-App.sh; fi
python_bin=${RELEASE_PYTHON:-.venv-linux/bin/python}
if [ ! -x "$python_bin" ]; then python_bin=python3; fi
"$engine" --json info | "$python_bin" -c 'import json,sys; d=json.load(sys.stdin); sys.exit(0 if d.get("protocol")==1 and d.get("engine_version")=="0.1.0" else "Expected trusted CyInstaller 0.1.0 / protocol 1")'
version=$("$python_bin" -c 'from skills import __version__; print(__version__)')
output=${RELEASE_OUTPUT:-"dist/releases/v$version-linux-x64"}
test ! -e dist/CyAICodex/_cyinstall || { echo 'The engine owns _cyinstall; do not add it to the payload.' >&2; exit 1; }
chmod +x .cyinstaller/hooks/finish-install-linux.cmd
"$engine" --json manifest validate .cyinstaller/cyinstaller.json
set -- --json release --manifest .cyinstaller/cyinstaller.json --changelog CHANGELOG.md --app-dir dist/CyAICodex --version "$version" --out "$output" --key "$key" --platform linux-x64
if [ -n "${PREVIOUS_RELEASE:-}" ]; then set -- "$@" --previous "$PREVIOUS_RELEASE"; fi
"$engine" "$@"
echo "Signed Linux release: $output"
