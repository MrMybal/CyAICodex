---
id: welcome
title: Welcome & how it works
description: Understand the local library and choose a route for your task.
section: Start here
order: 0
revision: 3
kind: guide
previous: ""
next: quick-start
---

## Your shared library {#content}

CyAICodex keeps reusable instructions (Skills) and image references in one local library. Write a procedure once, review it and publish it for the AI clients working on the relevant projects.

A **Skill** describes when and how to perform a task. An **image resource** preserves an original and its preservation rules. An **MCP connection** gives a client access to published resources in a defined scope: global, project type or a specific project.

## Choose your starting point {#start}

| Your goal | Suggested route |
| --- | --- |
| First use | [Quick start](doc:quick-start#content), then [create a Skill](doc:skills#content). |
| Share with an AI | [Projects and scope](doc:projects#content), then [connect a client](doc:mcp#content). |
| Try a complete example | [Shared checklist tutorial](doc:example-workflow#content). |
| Draft with a model | [Integrated assistant](doc:assistant#content) and [provider choices](doc:providers#content). |
| Protect or repair the library | [Backup](doc:backup#content), [updates](doc:updates#content) and [troubleshooting](doc:troubleshooting#content). |

## One library, multiple clients {#diagram-1}

```diagram
{
  "type": "flow",
  "title": "One library, multiple clients",
  "nodes": [
    {
      "id": "n0",
      "label": "You & the browser",
      "x": 0,
      "y": 20,
      "width": 240
    },
    {
      "id": "n1",
      "label": "CyAICodex local server",
      "x": 280,
      "y": 20,
      "width": 240
    },
    {
      "id": "n2",
      "label": "Your AI clients",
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
  "description": "The browser manages the library; AI clients consult published resources through the local MCP server."
}
```

- **You and the browser** — Create, organize and review resources.
- **CyAICodex local server** — Store the library and answer MCP clients.
- **Your AI clients** — Codex, Claude, OpenCode or another MCP client.

The browser is the interface. The local process runs the server; closing the tab leaves it available while the machine is awake. The published Windows version and the Linux preview use this arrangement. Read the platform requirements for [Windows](doc:windows#content) or [Linux](doc:linux#content) before installation.

The integrated assistant helps draft content with your chosen provider. Its provider connection is separate from an external client's MCP access. Tool access alone does not ensure an agent consults the library: its instructions and your request guide its use.

This manual, screenshots and diagrams are bundled. Reading needs no application server, Internet connection or AI account. External services and online downloads require their own access.

Previous/Next follows a learning path; the tree lets you consult a topic directly. See the [reading and search controls](doc:language#reader). Screenshots contain sample data.
