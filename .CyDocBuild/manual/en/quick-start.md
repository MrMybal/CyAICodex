---
id: quick-start
title: Quick start
description: Install, create a first Skill and connect an AI client.
section: Start here
order: 1
revision: 6
parent: welcome
kind: guide
previous: welcome
next: skills
---

## Set up your library {#content}

**Goal:** create a Skill and confirm an AI client can read it.

**Prerequisites:** a package for your platform and, for the last two steps, an installed MCP client. Windows and Linux x64 packages are available for version 0.10.0. The library also works without an AI.

```steps
{
  "items": [
    {
      "title": "Install and open",
      "body": "Run the installer for your platform, then open CyAICodex from the launcher, shortcut or CY notification icon. Keep the complete installed folder, including `_internal`, `_cyinstall`, `_hooks` and `Documentation`. Python is bundled.",
      "result": "The Library page opens in your browser.",
      "troubleshooting": "[Windows](doc:windows#content) · [Linux preview](doc:linux#content) · [Page unavailable](doc:troubleshooting#startup)"
    },
    {
      "title": "Create your first record",
      "body": "In **Library > New skill**, use the title “Documentation review”, a summary and a simple instruction: “Check links and state the expected result of each step.” Choose a category and **Global** scope. Save it as a draft.",
      "result": "The record appears under the Drafts filter. MCP cannot access it yet.",
      "troubleshooting": "Check the [fields and states](doc:skills#content), then clear search filters."
    },
    {
      "title": "Review and publish",
      "body": "Reopen the record, review it, choose **Published** and save. Search for its title in Library.",
      "result": "The record appears in the published resource list.",
      "troubleshooting": "Check status, scope and [filters](doc:search#content)."
    },
    {
      "title": "Connect your client",
      "body": "In **Connections > Configure and test**, select an installed client, global scope and global inclusion. Keep read-only access for this trial. Configure and test, then reconnect MCP in the client or restart that client.",
      "result": "The connection test succeeds and the client can list CyAICodex tools.",
      "troubleshooting": "Follow the [connection guide](doc:mcp#content) or [another client setup](doc:manual-setup#content)."
    },
    {
      "title": "Confirm an actual read",
      "body": "In the AI client, ask it to find and read “Documentation review” in CyAICodex. Context, search and retrieval use `get_context`, `search_skills` and `get_skill`.",
      "result": "The client reads the title and instructions you saved in the intended scope.",
      "troubleshooting": "If the record is missing, check [context and publication](doc:troubleshooting#missing-resource). A successful connection test alone does not prove it read this record."
    }
  ]
}
```

English and French GitHub starter checklists are added once. Updates preserve your adaptations. Continue with the [sharing tutorial](doc:example-workflow#content) or [image references](doc:images#content).

## Screenshot {#illustration}

```image
{"id": "quick-start-illustration", "src": "assets/images/skills-library.jpg", "alt": "Library overview: search, scope filters and published Skills.", "title": "Library overview: search, scope filters and published Skills.", "controls": "minimal"}
```
