---
id: backup
title: Export, full backup and restore
description: Choose a JSON export or back up and restore the complete library.
section: Daily use
order: 14
revision: 3
kind: guide
previous: assistant
next: updates
---

## Protect your library {#content}


A JSON export lets you inspect or share Skills. A complete data-folder copy lets you restore the library.

## Choose the backup you need {#diagram-1}

```diagram
{
  "type": "flow",
  "title": "Choose the backup you need",
  "nodes": [
    {
      "id": "need",
      "label": "What to keep?",
      "x": 0,
      "y": 95,
      "width": 180
    },
    {
      "id": "export",
      "label": "JSON Skill export",
      "x": 240,
      "y": 0,
      "width": 240
    },
    {
      "id": "backup",
      "label": "Complete data backup",
      "x": 240,
      "y": 190,
      "width": 240
    },
    {
      "id": "restore",
      "label": "Restore the full copy",
      "x": 560,
      "y": 190,
      "width": 240
    }
  ],
  "edges": [
    {
      "from": "need",
      "to": "export",
      "label": "Skills only"
    },
    {
      "from": "need",
      "to": "backup",
      "label": "All data"
    },
    {
      "from": "backup",
      "to": "restore"
    }
  ],
  "description": "Choose a JSON export for Skill records or a stopped data-folder copy to restore the complete library."
}
```

- **Export library** — JSON: Skills and classification to inspect or share.
- **Full backup** — Stop CyAICodex and copy the entire data folder.
- **Restore** — Stop, preserve current data, restore a complete backup.

Export library at the bottom of Library downloads skills.json: Skill records and classification without account keys or tokens. It is not a full backup of images, settings, credentials and history. This version has no general JSON import button.

## Full backup {#full-backup}

1. Quit and stop the tray server. Close/disconnect MCP clients so they do not restart it immediately.
2. Find the data folder in the table below, then copy the entire folder to your backup location. The `--data-dir` option can override this location.
3. Keep originals, database and companion SQLite files together. Protect the backup: it can contain private instructions and connection information.

| Installation | Default data folder |
| --- | --- |
| Installed Windows | `%LOCALAPPDATA%\CyAICodex\data` |
| Linux, installed or source | `$XDG_DATA_HOME/CyAICodex/data`, normally `~/.local/share/CyAICodex/data` |
| Windows source or portable copy | `data/` beside the application, unless configured otherwise |

## Restore {#restore}

1. Stop the server and clients again. Keep the current data folder separately as a recovery copy.
2. Restore the complete backup to the intended data location and reopen CyAICodex.
3. Check representative Skills, image originals, history and connections.

```callout
{"type": "tip", "title": "Remember", "body": "DPAPI credentials are tied to the Windows account/profile that encrypted them. Another account/PC may require entering credentials again. Older libraries may use methodes.sqlite3; new ones use skills.sqlite3. Do not rename or merge open databases manually."}
```

On Linux, API keys use the session’s Secret Service keyring, separate from the data folder. Copying `data/` does not make these keys portable. Reconnect providers on the destination machine. A successful restore lets you open the expected records, originals and history; then test connections again.
