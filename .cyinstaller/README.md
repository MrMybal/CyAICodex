# CyInstaller integration

CyAICodex 0.10.0 delegates updates to CyInstaller 0.1.0, protocol 1. The permanent identity is `mrmybal.cyaicodex`. The public trust key is in `cyinstaller.json`; retain that identity and key for subsequent releases. Never put a private signing key in this checkout or payload.

## Build and sign locally

Use a trusted compiled Windows x64 engine with its matching `cyinstall-ui.exe` alongside it. The application bundles Python and the required runtime DLLs; no separate Python, Node.js or VC runtime download is needed by this manifest. Node.js is a documentation build dependency only.

```powershell
# First release: creates dist/releases/v0.10.0, which must not already contain a release.
.\Build-Installer.ps1 -EnginePath 'C:\tools\CyInstaller' `
  -SigningKey 'C:\private\CyAICodex\publisher.key'

# After advancing the app, PE resource, documentation and changelog versions:
.\Build-Installer.ps1 -EnginePath 'C:\tools\CyInstaller' `
  -SigningKey 'C:\private\CyAICodex\publisher.key' `
  -Previous 'C:\release-archive\v0.10.0\update.json'
```

`-EnginePath` also accepts the CLI executable itself. Environment defaults are `CYINSTALLER_ENGINE_DIR` and `CYINSTALLER_SIGNING_KEY_PATH`. Without a key argument/environment value, the script uses `%LOCALAPPDATA%\CyAICodex\signing\cyinstaller\publisher.key`. Back up this key outside the repository. `-SkipAppBuild` reuses an already complete `dist/CyAICodex`; `-Output` selects a new release directory. The engine validates the matching key, manifest, version and previous release.

Publish **every** generated file together to `MrMybal/CyAICodex`: offline setup, web setup, application ZIP, engine ZIP, `cyinstaller.json`, `update.json`, `update.json.sig` and `SHA256SUMS.txt`. Keep previous signed `update.json` for the next `--previous` build. The first release has no CyInstaller predecessor; do not pass the old Inno release as `--previous`. Publisher signatures authenticate update metadata and payloads; the generated Windows EXEs are not Authenticode-signed.

Runtime GitHub access is anonymous. Private publisher credentials are used only outside the application for source/release administration. Web setup and online checks require the complete application release to be publicly readable.

## Linux builds

Build natively on Ubuntu 22.04 x64 for compatibility with the tested Ubuntu 24.04 runtime. Install Python 3.10+, its venv/dev packages, build-essential, python3-gi, python3-gi-cairo, gir1.2-gtk-3.0 and gir1.2-ayatanaappindicator3-0. A desktop needs `xdg-open`, a browser and a notification area; Secret Service is needed for saved API keys. The installed executable bundles Python. Node.js is only needed when regenerating the manual.

```sh
./Build-App.sh
CYINSTALLER_ENGINE_DIR=/opt/trusted-cyinstaller/bin \
CYINSTALLER_SIGNING_KEY_PATH=/private/publisher.key \
SKIP_APP_BUILD=1 ./Build-Installer.sh
```

Use the matching trusted native engine CLI/UI pair, version 0.1.0 / protocol 1, with the [Linux startup recovery patch](patches/README.md) applied before compilation. The bundled Linux engine uses this correction; do not replace it with the stock 0.1.0 UI. `RELEASE_OUTPUT` selects a fresh output directory; `PREVIOUS_RELEASE` is the preceding signed update.json. Keep the key outside the checkout. The build limits GTK resources to the required runtime and EN/FR translations, and materializes internal library aliases because CyInstaller only accepts regular-file ZIP payloads. `_hooks/finish-install-{os}.cmd` is selected by the engine: Windows batch on Windows, executable POSIX shell on Linux.

For native acceptance, use `python tools/verify_cyinstaller.py --first <release-directory> --next <compiled-next-release-directory> --work test-results/<new-directory>`. On Linux, run it in an unlocked Secret Service session; graphical checks need X11 and a tray host (`PYSTRAY_BACKEND=xorg` was tested with trayer). The optional `tools/verify_linux_desktop.py` needs Playwright/Chromium, Pillow, httpx and xdotool. It uses a fixture at the desktop-opener boundary and renders the installed reader from file:// separately.

When publishing both platforms, combine their assets with the engine's `release-manifest` command and sign that single update.json. Do not overwrite one platform's metadata with the other's. Recreate SHA256SUMS.txt after signing. The publisher key and application identity stay the same on both platforms.

## First transition from Inno Setup (Windows)

Use the offline setup manually from a trusted distribution channel. The previous updater's GitHub checksum alone cannot establish publisher trust for an automatic bootstrap. Never manufacture `_cyinstall` or receipt files.

The default program directory is `%LOCALAPPDATA%\Programs\CyAICodex` on Windows and `~/.local/opt/CyAICodex` on Linux. `install.allow_custom_dir` stays true: any suitable directory can be selected with the required permissions. The parent location, permanent ID, publisher key, scope and user-data paths are unchanged. Shortcuts and uninstall labels use `app.name` (`CyAICodex`). Only per-user installation is supported.

A first installation refuses a nonempty target **before** legacy actions. If an old installer owns the intended destination, stop its processes, back up its data outside both program folders, run its trusted uninstaller with data retention, and verify that the canonical target is available before setup. Do not add a suffix to bypass the check.

Existing managed installs retain their recorded paths during updates. To relocate one, stop the app/clients, back up the full data folder, use supported uninstall retaining data, then reinstall into the available canonical/custom destination and retest MCP configurations. Never rename a managed folder or edit receipts/registry paths. The bilingual user procedure is in the manual’s Updates chapter, `existing-directory` section.

Keep `%LOCALAPPDATA%\CyAICodex\data` in place and make an external stopped-library backup first. This SQLite folder holds content **and preferences**; `paths.config` is a separate reserved configuration folder, not another copy of the library. Engine cache/log folders are separate as well. Default uninstall preserves data; explicitly cleaning data removes the library and preferences. User documents are never part of the managed payload.

The post-install/update hook backs up an existing SQLite database and initializes examples. Only after the new server is healthy and confirmed does it reconnect recognized MCP entries, preserve unrelated client policies, and retire a legacy `Methode` Run value **if it points exactly to the recorded previous CyAICodex executable**. Sandbox tests skip all real client/Run changes. Remove the old program separately after verification; repair new shortcuts if the old uninstaller removes a shared shortcut name. There is no automatic destructive legacy uninstaller hook.

## Application contract

- `skills/cyinstaller.py` is the sole process adapter. Engine paths are relative to the explicit installed root; no engine lookup through PATH.
- `startup` precedes library/server initialization. Code 103 launches the installed rollback window and exits normally. `confirm` follows library initialization, a working shutdown window and an HTTP health response (and tray readiness when enabled).
- Settings/manual checks run in FastAPI worker threads. Scheduled checks use `check --auto`; manual checks omit it. No app-side SemVer, release selection, network download or payload handling remains.
- Results parse the final protocol-1 `type: result`, including nonzero result/exit codes. Codes 100/102 mean available/ready; skipped and cached results do not claim a fresh successful check. Errors preserve engine codes and details.
- Opening `update ui --wait-pid PID --relaunch` leaves the server alive. Only accepted engine actions request WM_CLOSE. A hidden top-level window handles that request for both tray and headless modes, stops idle MCP bridges, and drains server requests normally. A blocked shutdown aborts replacement rather than forcing termination.
- `--cy-updated-from` is accepted and logged. Relaunch arguments preserve the port, data directory and headless mode. Missing engine/registration in a packaged app requires setup/repair; source builds explicitly disable automatic updates.
- Startup changes use engine `modify --set start_with_windows=...` and retain the current port/data arguments in its advanced `startup_arguments` option; its startup shortcut and uninstall remain consistent. Only the old, unmanaged source/legacy path retains its original Run setting support.

## Verification

```powershell
.\.venv\Scripts\python.exe -m pytest -q
node .CyDocBuild/build.mjs --check

# Two complete REAL app releases with different compiled versions, same id/key,
# and --previous on the second. Use a NEW work directory each run.
.\.venv\Scripts\python.exe tools/verify_cyinstaller.py `
  --first dist/releases/v0.10.0 --next C:\release-archive\v0.10.1 `
  --work test-results/cyinstaller-acceptance --window
```

The opt-in Windows acceptance uses `CYI_SANDBOX` and the engine's local signed-release provider `CYI_RELEASES_DIR`. It checks offline setup, occupied targets, a realistic retained library, the installed adapter, signature/payload rejection, offline results, normal close/relaunch, startup confirmation, rollback and default uninstall. `--window` pauses for a real **Later** interaction; create the indicated `continue` file only after observing that result. No receipt is fabricated. Logs and private test fixtures remain under ignored `test-results/`.

## Release automation status

Generation is local, not dependent on a broken example workflow. At integration time, the private `MrMybal/CyInstaller` repository had neither a `v0.1.0` engine release nor a `v1` reusable-workflow tag. Do not activate those references until their existence and download access are verified. A template is kept here as `release-workflow.example.yml`, outside `.github/workflows`. Cross-repository private engine downloads need a publisher-only access mechanism; never ship it in the application. GitHub-hosted online update/web setup acceptance follows publication of the complete signed application release.

## Repackage validated binaries

For a manifest/documentation-only correction, keep the application version and compiled executable/runtime bytes. Use `Build-Installer.ps1 -SkipAppBuild -Output <fresh-directory>` or `SKIP_APP_BUILD=1 RELEASE_OUTPUT=<fresh-directory> ./Build-Installer.sh` with the validated application folder and matching existing engine. The Linux script accepts system Python for reading version metadata when reusing a payload; a build virtual environment is required only for compilation. Regenerate affected ZIP payloads, offline/web setups, the merged update manifest, publisher signature and checksums together. Replace the previous release set only after isolated default/custom-location installation, startup, update and uninstall validation.

Reference: CyInstaller main `d0d6ae28e4cbcf3139e97bcb7a42d1e33fa17e79`, `AGENTS.md` and `Documentation/DocData/guides/CYINSTALLER-INTEGRATION.fr.md`. Packaging remains local; source pushes use `[skip ci]` to avoid the documentation workflow.
