# CyInstaller integration

CyAICodex 0.10.0 delegates installation and updates to the corrected native CyInstaller 0.1.1 engines, protocol 1. The permanent identity is `mrmybal.cyaicodex`. The manifest uses exactly `"signing": {"mode": "github"}`. Releases are verified through the public distribution repository and SHA-256 hashes. No publisher key, private key, signature file or signing option is used.

<a id="build-and-sign-locally"></a>

## Package existing binaries locally

Use a trusted native CLI with its matching UI beside it. The application bundles Python and its required runtime libraries; Node.js is only needed to rebuild documentation. Do not use the old `Build-Installer.ps1`/`.sh` wrappers for this regeneration: those wrappers target engine 0.1.0 and signed metadata. Call the corrected engine directly.

```powershell
& 'D:\_Project\CyInstaller\build\linux-formats-windows-bin\cyinstall.exe' manifest validate .cyinstaller/cyinstaller.json
& 'D:\_Project\CyInstaller\build\linux-formats-windows-bin\cyinstall.exe' release --manifest .cyinstaller/cyinstaller.json --changelog CHANGELOG.md --app-dir C:\release-work\app-win --version 0.10.0 --out C:\release-work\win-release
```

<a id="linux-builds"></a>

In the existing Linux WSL distribution, use the native engine and the existing Linux application files:

```sh
~/cyi-verify/bin/cyinstall release --manifest .cyinstaller/cyinstaller.json --changelog CHANGELOG.md --app-dir /tmp/cyaicodex-release/app-linux --version 0.10.0 --out /tmp/cyaicodex-release/linux-release
```

<a id="repackage-validated-binaries"></a>

For this regeneration, extract each original platform ZIP without changing its application files. Remove its `_hooks/` input folder: the engine copies hooks from `.cyinstaller/hooks/`. Preserve the original release as `dist/releases/v0.10.0.ancien`. Keep the application version and tag; do not pass `--previous`, because this is the first published application version. For later higher application versions, provide the preceding compatible update manifest through `--previous`.

Combine both platform asset sets, retaining their identical shared `cyinstaller.json`. Run `release-manifest --manifest .cyinstaller/cyinstaller.json --changelog CHANGELOG.md --version 0.10.0 --assets <combined-release-folder>` and regenerate `SHA256SUMS.txt` over every other file. Do not sign the metadata. Publish all 11 generated assets: two application ZIPs, two engine ZIPs, two offline setups, two web setups, `cyinstaller.json`, `update.json` and `SHA256SUMS.txt`. There is no `update.json.sig` in github mode.

Runtime GitHub access is anonymous. Publisher account credentials remain outside the application and are used only for repository/release administration. Online setup and update checks require publicly readable release assets. Windows EXEs are not Authenticode-signed. SHA-256 checks do not constitute a publisher signature.

## Native checks and existing installations

Set both `CYI_SANDBOX` and `CYI_RELEASES_DIR` to temporary roots. The provider contains `MrMybal/CyAICodex/v0.10.0/` copied from the complete new release. Use each installed `_cyinstall/cyinstall` CLI for `verify`, `check`, `repair` and `uninstall`; never create or edit receipts manually.

A healthy repeated `--silent` setup returns 18. A damaged same-version installation is repaired with code 0. Test retained unrelated files through supported uninstall/reinstall. An original installation whose receipt pins the former Ed25519 policy cannot silently acquire github trust: record the actual old-engine check/repair and new-setup results without rewriting its trust. Preserve its data and use a supported, backed-up uninstall/reinstall when this transition is required. The accepted step-6b results are recorded in `VALIDATION.md`.

The 0.1.1 engines are built from CyInstaller main at or after commit `6579b5d`. No GitHub Actions workflow is used. The current application/runtime/reader files are reused unchanged; only engine binaries, setup packaging and release metadata change.

## First transition from Inno Setup (Windows)

Use the offline setup manually from a trusted distribution channel. The previous updater's GitHub checksum alone cannot establish publisher trust for an automatic bootstrap. Never manufacture `_cyinstall` or receipt files.

The default program directory is `%LOCALAPPDATA%\Programs\CyAICodex` on Windows and `~/.local/opt/CyAICodex` on Linux. `install.allow_custom_dir` stays true: any suitable directory can be selected with the required permissions. The parent location, permanent ID, publisher, scope and user-data paths are unchanged. Shortcuts and uninstall labels use `app.name` (`CyAICodex`). Only per-user installation is supported.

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

# Two complete REAL app releases with different compiled versions, same identity and verification mode,
# and --previous on the second. Use a NEW work directory each run.
.\.venv\Scripts\python.exe tools/verify_cyinstaller.py `
  --first dist/releases/v0.10.0 --next C:\release-archive\v0.10.1 `
  --work test-results/cyinstaller-acceptance --window
```

The historical opt-in Windows acceptance uses `CYI_SANDBOX` and the engine's local release provider `CYI_RELEASES_DIR`. It checks offline setup, occupied targets, a realistic retained library, the installed adapter, signature/payload rejection, offline results, normal close/relaunch, startup confirmation, rollback and default uninstall. `--window` pauses for a real **Later** interaction; create the indicated `continue` file only after observing that result. No receipt is fabricated. Logs and private test fixtures remain under ignored `test-results/`.

## Release automation status

Packaging and publication are local. Source pushes use `[skip ci]`; no Actions workflow is invoked. Replacing mutable release assets does not move the existing application tag. Re-read GitHub metadata after upload and independently download every public asset to compare its size and SHA-256 with the local release and `SHA256SUMS.txt`. An immutable release must be reported, never deleted to bypass immutability.

Reference: CyInstaller main `6026757a0f239acae66dffa23233177b0d38a8c7`, `AGENTS.md` and `Documentation/DocData/guides/CYINSTALLER-INTEGRATION.fr.md`.
