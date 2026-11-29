# Linux engine patch

CyInstaller 0.1.0's startup recovery UI uses the Windows executable name for its rollback/keep relaunch. CyAICodex's Linux packages use a native build of that engine with `linux-startup-relaunch.patch`, selecting `Manifest::target()` instead. The Windows platform selection is unchanged. The source repository itself is not modified by the application build.

Apply the patch to an isolated checkout/copy of the trusted CyInstaller 0.1.0 source before building its Linux CLI/UI pair:

```sh
git apply --check /path/to/CyAICodex/.cyinstaller/patches/linux-startup-relaunch.patch
git apply /path/to/CyAICodex/.cyinstaller/patches/linux-startup-relaunch.patch
# Build cyinstall and cyinstall-ui using CyInstaller's native build instructions.
```

Keep the patch with the corresponding source when distributing the patched engine. The engine retains its MIT license and protocol 1. Once an upstream release includes the fix, update the pinned engine version and repeat native acceptance before retiring the patch; do not reintroduce the stock 0.1.0 UI into a Linux package.

The native recovery runner is `tools/verify_linux_recovery.py`. Run it under X11 with xdotool, Pillow and httpx installed, passing two real signed release folders and a new work folder under `test-results`. It exercises the application's code-103 handoff and the actual rollback/keep buttons, including native relaunch and health confirmation.
