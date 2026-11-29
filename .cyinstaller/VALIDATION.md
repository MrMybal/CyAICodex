# Integration validation

Validated locally on Windows x64, 2026-11-27, for CyAICodex 0.10.0 and CyInstaller 0.1.0 / protocol 1.

- **100 automated Windows regression tests passed**, with 5 Linux-only cases skipped (`.venv/Scripts/python.exe -m pytest -q`).
- **29 native acceptance checks passed** against the complete signed 0.10.0 setup and a compiled 0.10.1 test release, using the real installed engine in `CYI_SANDBOX` with `CYI_RELEASES_DIR`.
- Fresh offline setup, nonempty target rejection, retained SQLite Skills/images/preferences/language and default uninstall preservation were exercised.
- Both enabling and disabling Windows startup were tested through the app API and engine-owned shortcut, preserving the custom port and library arguments.
- A real stdio MCP client initialized, remained connected during checks/preloading, and released its executable on normal server shutdown.
- Signature tampering, payload tampering, offline results, concurrent operation locking and an executable held open without delete sharing were exercised. Failed replacement kept the previous receipt and usable application; retry succeeded.
- A real update closed the app normally, replaced files, relaunched the next version with `--cy-updated-from`, and cleared pending startup confirmation after health readiness.
- Rollback, three unconfirmed launches followed by code 103, another rollback, tray startup and final uninstall with library preservation passed.
- The generated payload was compared byte-for-byte with the complete application output. Documentation, dependency notices and checksums were present; the engine directory was supplied by the installer.
- The 72-page English/French CyDoc manual validates. The public showcase download remains the last actually published release until 0.10.0 publication.

## Native Linux validation — 2026-11-27

The same final signed Linux x64 application/setup files were tested on two isolated VirtualBox guests. The existing shared VMs were not restarted, paused or reconfigured. Native builds used Ubuntu 22.04 with Python 3.10; Ubuntu 24.04 ran those bundled binaries without recompilation.

| System | Kernel | glibc | Source regression | Real installed acceptance |
| --- | --- | --- | --- | --- |
| Ubuntu 22.04.5 x64 | 5.15.0-203 | 2.35 | 93 passed, 12 Windows-only skipped | 33 passed |
| Ubuntu 24.04.5 x64 | 6.8.0-147 | 2.39 | 93 passed, 12 Windows-only skipped | 33 passed |

The 33 native checks cover fresh offline setup, occupied-directory rejection, retained Skills/images/preferences, actual installed Python runtime, project-scoped API search, original image serving, EN/FR switching, real Secret Service encryption/decryption against a local provider fixture, engine-owned XDG login startup on/off, a live stdio MCP handshake, signed release discovery, signature/hash tampering, offline results, operation locking, verified preloading, graceful SIGTERM and idle bridge closure, update/relaunch/health confirmation, rollback, code 103 after unconfirmed starts and default uninstall preserving the library.

The graphical `.run` wizard completed with screenshots of every page in English on 22.04 and French on 24.04. Another **13 desktop/browser checks passed** on 22.04: X11 tray readiness with trayer, EN/FR app rendering, F1 and Linux contextual-help dispatch to a recorded desktop-opener fixture, installed CyDoc file:// rendering and local images in both languages, no manual HTTP/CDN requests, no JavaScript errors, the real installed update window and an actual **Later** click preserving the same server process. The default browser/MIME configuration of a user's desktop is not replaced by that opener fixture.

The mixed-platform signed release metadata was also exercised by the native Linux websetup against the local release provider on 24.04. It selected, verified and installed the Linux payload. Windows retained **7 fresh native setup/startup/shutdown/uninstall smoke checks** after the shared manifest change, in addition to the earlier full 29-check Windows update run.

The Linux package limits GTK theme/icon collection and materializes 18 internal library aliases as regular files. This avoids duplicate ZIP names and unnecessary desktop resources; real installs, image display and tray startup were then rechecked. Both platform payloads and asset hashes were checked. Detailed reports, screenshots and artifact hashes remain under ignored `test-results/linux/`. Temporary guests, disks and temporary authentication/signing material are removed after collecting evidence.

Reproduction commands and the release contract are in [README.md](README.md). The acceptance runner requires two actual compiled application versions; 0.10.1 was a local test fixture, not a published release. Detailed local evidence is under ignored `test-results/cyinstaller-verification/` and `test-results/cyinstaller-audit/`.

## Linux recovery correction

Source inspection found a Windows-only executable lookup in CyInstaller 0.1.0's startup recovery relaunch. The Linux packages now include a native engine build with [linux-startup-relaunch.patch](patches/linux-startup-relaunch.patch), selecting Manifest::target(). The original CyInstaller repository was not modified. The patch and explanation are included in the Linux payload under licenses/CyInstaller/patches/. The engine retains protocol 1 and version 0.1.0; its exact binaries are identified by the signed engine asset hash.

The final patched packages again passed all **33 native acceptance checks on each Ubuntu**. Another **8 recovery checks passed on each system**: application code-103 handoff, visible recovery dialog, actual rollback click, native 0.10.0 relaunch and health confirmation, actual keep click, native 0.10.1 relaunch and health confirmation, and clean uninstall. The patched wizard also completed in EN on 22.04 and FR on 24.04. Do not substitute the stock 0.1.0 UI for this patched Linux build.

Application executable/resources were compared with the prior browser-tested payload: their bytes are unchanged. The repack adds only 96 copyright/license/patch notice files for bundled Linux components. The 13 desktop/browser checks therefore cover the same app/manual bytes; engine behavior was independently rechecked. Detailed evidence is in test-results/linux/evidence/{jammy,noble}/patched-*.json and corresponding logs/screenshots.

## Remaining external/manual checks


- The installed update window was launched while the server stayed active. Computer Use capture failed with `window capture timed out`; the visual wizard, actual **Later** click and interactive rollback choice still need manual verification. No UI interaction is claimed as completed.
- That preceding UI limitation concerns Windows. Linux wizard rendering and **Later** were tested as described above. The actual Linux recovery rollback/keep choices were subsequently verified with the corrected engine. Accepting a normal update through its graphical button remains separate from successful native CLI update checks.
- Linux coverage is Ubuntu x64 and X11 (explicit xorg tray backend), plus headless mode. Other distributions, Wayland, ARM, the AppIndicator-host desktop combinations and real signed-in vendor account generation are not validated by these fixtures. No paid provider request was made.
- GitHub-hosted discovery, online setup and download acceptance require publication of the complete signed application release. Local signed-release provider tests do not replace that network check.
- The release workflow example is inactive. Verify the engine release/workflow references and publisher-only private engine download access before enabling it. Private signing credentials are not part of the app or repository.
- Windows setup/executables are not Authenticode-signed. The CyInstaller update metadata and payload trust use the pinned publisher signature.

## Installation-folder correction — 2026-11-29

CyAICodex remains 0.10.0. The 326 Windows and 626 Linux payload files outside the manual/changelog match the previously validated archives byte-for-byte. Both existing native engines are reused; no application or engine compilation was performed. Only the default folder changes in the manifest: `{programs}/CyAICodex`, with the original parent, `allow_custom_dir: true`, identity, signing authority and data/config/cache/log paths retained.

- 102 Windows source regression tests passed; five Linux-only tests were skipped on that host.
- 37 real installer/maintenance/startup/uninstall checks passed on Windows, and 37 in the existing Ubuntu 24.04 WSL distribution. Each uses an isolated `CYI_SANDBOX`: original suffixed installation recognition without relocation, same-version maintenance code 18, retained library/language/options, supported uninstall/reinstall, default and custom destinations, occupied-target rejection, engine-owned login shortcut and full payload repair.
- Ten signed-update checks passed per platform, including actual application update discovery, signature/hash-verified download, graceful shutdown, payload replacement, relaunch with `--cy-updated-from`, health confirmation and retained data/settings/location. A private `0.10.0-qa` package label exercises version progression with the same validated 0.10.0 executable bytes; it is a test fixture, not another application build or published release. Receipts are produced by the engine, never fabricated.
- The merged release contains both platforms, the original native engines, offline/web setups, ZIP payloads, the manifest, Ed25519 signature and checksums. Signature and all SHA-256 values were verified independently.
- The complete 72-page bilingual offline manual matches the generated payloads. Local showcase generation also validates both languages and links.

These are native CLI/sandbox checks, not graphical wizard or production-registration tests. Windows custom-path coverage includes spaces and accented characters. Linux custom-path coverage includes spaces; the supplied CyInstaller 0.1.0 engine rejects accented path characters with a filesystem conversion error. This upstream limitation is stated in both README editions and does not justify renaming existing installations or changing their metadata.

Detailed local evidence is retained under ignored `test-results/package-path-fix/`. Builds and publication are local; the source commit uses `[skip ci]`.
