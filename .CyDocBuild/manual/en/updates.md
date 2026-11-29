---
id: updates
title: Updates, migration and uninstall
description: Check for updates, migrate a portable library or uninstall.
section: Daily use
order: 15
revision: 5
kind: guide
previous: backup
next: ""
---

## Signed updates with CyInstaller {#content}

Starting with 0.10.0, Settings > Updates uses the installed CyInstaller engine. Development builds disable updates. A missing engine or receipt needs repair; the application does not fall back to the old updater.

1. Save open edits, then choose Check for updates. An explicit check is immediate; automatic checks respect the engine's six-hour interval and your preference.
2. Choose stable or beta and optionally preload verified updates. Preloading does not install anything. Public GitHub release files are used without Git credentials or personal access tokens.
3. Choose Open CyInstaller. Its window displays release notes and verifies the publisher signature and payload integrity before applying a release.
4. Later leaves the server running. If you accept, the engine requests a normal shutdown, waits for the application and MCP bridges to close, replaces the program and relaunches it. Clients may need to reconnect.

The app confirms startup only after the library and local server are healthy. After repeated unconfirmed launches, CyInstaller offers rollback. A failed check is shown as an error with its engine code, never as up to date. Offline cached results are explicitly labelled.

## First migration and portable libraries {#portable-migration}

The first CyInstaller setup is a manual transition from the old installer. Download the offline setup from a trusted release; the old SHA-256-only updater cannot authenticate this new publisher channel.

1. Stop CyAICodex, its old updater and MCP clients that could restart it. Back up the complete stopped data folder outside the program folders and verify that copy.
2. The proposed Windows destination is `%LOCALAPPDATA%\Programs\CyAICodex`; on Linux it is `~/.local/opt/CyAICodex`. You can select another folder with the necessary permissions. The engine rejects a nonempty target before any migration action.
3. If the old program occupies the intended destination, first use its official uninstaller while retaining the library, then verify that the program folder is available. Do not delete unidentified user files or add a suffix to bypass rejection. Keep the trusted old installer and backup for recovery.
4. Run the new setup in the available destination. The Windows library stays at `%LOCALAPPDATA%\CyAICodex\data`; Linux retains `$XDG_DATA_HOME/CyAICodex/data`. Skills, images, tokens, settings and language are not moved with the program.
5. Open the app, inspect the library and test clients again in **Connections > Configure and test**. Other client settings remain intact. Keep the backup until these checks succeed.

## Existing installation in a suffixed folder {#existing-directory}

A new default does not move an existing installation. A CyInstaller update keeps its registered folder, even when it still has the former `-CyInstaller` suffix; you can continue using it there.

To change location, stop the server and clients, back up the entire library outside the program folder, then use normal uninstall **with data retention**. Reinstall with the trusted setup in the proposed `CyAICodex` folder or another available custom location. Reopen the library and reconfigure/test MCP clients if their executable paths changed. API credentials may depend on the original account or keyring.

Do not rename an installed folder or edit `_cyinstall` receipts or the registry by hand. This version provides no automatic relocation for managed installations.

For a portable library, stop it and copy its **whole data folder** to the canonical data location above **before the first setup**, only if the destination is absent or empty. Keep the original and an external backup. An existing library must not be overwritten; no automatic library merge is provided. Reconfigure portable MCP paths from Connections. The old `/LEGACYDATA` Inno argument is not supported by CyInstaller.

## Repair and uninstall {#uninstall}

Use the installed setup's maintenance window or Windows Apps for CyAICodex. Default uninstall preserves configuration and library data; destructive clean removal is a separate explicit option. The SQLite library contains both content and preferences, so keep **data** to retain Skills, images and app settings. Credentials may be Windows-account bound. Uninstall does not revoke provider accounts or remove every AI client's configuration.

Keep `_internal`, `Documentation` and the engine-owned `_cyinstall` beside the executable. If engine files or registration are missing, use the trusted setup's repair action; do not construct receipts yourself. See [troubleshooting](troubleshooting.md#content) for network, signature and locked-file errors.
