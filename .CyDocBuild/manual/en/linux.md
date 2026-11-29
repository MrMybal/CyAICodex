---
id: linux
title: Linux installation and session startup
description: Install the Linux build, keep MCP running and use the session keyring.
section: Start here
order: 13
revision: 3
parent: quick-start
kind: guide
previous: quick-start
next: skills
---

## Install and start {#content}

Use the native Linux x64 `.run` installer. Make it executable with `chmod +x CyAICodex-0.10.0-linux-x64-setup.run`, then run it from your desktop or terminal. Python is bundled with the installed application. Keep the complete installed folder, including `_internal`, `_cyinstall`, `_hooks` and `Documentation`.

The per-user program folder is normally `~/.local/opt/CyAICodex`. The library is at `$XDG_DATA_HOME/CyAICodex/data` (normally `~/.local/share/CyAICodex/data`). It contains Skills, images and preferences. Back up the whole stopped library. Default uninstall preserves it. See [updates and uninstall](updates.md#uninstall).

Open the installed launcher or notification icon. Closing the browser keeps the local server active. To stop the server, use the tray menu or `CyAICodex --stop`. Without a graphical session, start `CyAICodex --headless --no-open`; MCP stdio connections can also start it on demand.

## Start at login {#startup}

Enable **Connections > Server availability > Start at login**, or the corresponding tray action. CyInstaller manages the XDG autostart entry and retains the current port/library arguments. Startup occurs after user login, not before it. The machine must remain awake.

An X11 desktop needs a notification area or compatible AppIndicator host to display the tray icon. Minimal sessions may need a tray panel. Headless MCP use does not require a desktop. Graphical backend and display-server coverage are listed in the release validation report; do not assume untested Wayland environments are validated.

## API credentials {#keys}

Linux uses the session's **Secret Service** keyring, for example GNOME Keyring. Unlock it before saving API credentials. A headless session can instead use the provider's environment variable. There is no plaintext key-storage fallback.

Windows DPAPI credentials cannot be decrypted on Linux. After copying a stopped Windows library, reconnect the API providers on Linux. Skills and image content remain separate from those encrypted credentials. Native client accounts and models must be installed/connected separately.

## Updates and local documentation {#updates}

The installed CyInstaller engine checks publisher signatures and payload hashes. Opening its update window leaves the app active; accepting an update requests normal shutdown, drains active server requests, replaces files and relaunches. Startup is confirmed after library/server health readiness. Use [the update guide](updates.md#content) for rollback and errors.

Documentation opens as a bundled `file://` reader. English is the default, French is included, and both use the same page/section identifiers. No documentation server, CDN or Internet connection is required.
