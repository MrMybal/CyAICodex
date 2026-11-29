---
id: mcp
title: Connect Codex, Claude Desktop or OpenCode
description: Connect a supported client to your local MCP library.
section: Connections
order: 7
revision: 3
kind: guide
previous: projects
next: example-workflow
---

## Configure and test a connection {#content}


1. Start CyAICodex and open Connections > Configure and test.
2. Choose token access, or existing local token-free access if deliberately enabled. Select scope, Include global and write rights where available.
3. On the target client’s card, click Configure and test. Recognized configurations are backed up; other servers are preserved. Invalid files and unrelated same-name entries are not overwritten.
4. Reconnect CyAICodex in the target client or restart that client. An open client may retain an older tool list.
5. Use Test only, then ask the AI itself for get_context, search_skills and get_skill to verify what it actually reads.

## MCP connection stages {#diagram-1}

```diagram
{
  "type": "flow",
  "title": "MCP connection stages",
  "nodes": [
    {
      "id": "n0",
      "label": "Server running",
      "x": 0,
      "y": 20,
      "width": 240
    },
    {
      "id": "n1",
      "label": "Client configured",
      "x": 280,
      "y": 20,
      "width": 240
    },
    {
      "id": "n2",
      "label": "MCP connection tested",
      "x": 560,
      "y": 20,
      "width": 240
    }
  ],
  "edges": [
    {
      "from": "n0",
      "to": "n1"
    },
    {
      "from": "n1",
      "to": "n2"
    }
  ],
  "description": "Configuration, connection testing and an actual record read are separate checks."
}
```

- **Server running** — CyAICodex answers locally.
- **Client configured** — The client has a CyAICodex entry.
- **MCP connection tested** — Initialize, tools/list and get_context completed.

The same application executable (`CyAICodex.exe` on Windows, `CyAICodex` on Linux) handles the interface and --mcp-stdio. Stdio clients can start the shared server on demand. Closing a client does not quit the independent tray server. A separate bridge executable is unnecessary.

```callout
{"type": "tip", "title": "Remember", "body": "Access to the library does not connect an assistant account. MCP setup and the integrated assistant’s provider login are separate tasks."}
```

**Confirm content access:** after testing, ask the client to read a known published record. Its title and instructions should match the library. If the test succeeds but the record is missing, check [context](doc:troubleshooting#missing-resource).
