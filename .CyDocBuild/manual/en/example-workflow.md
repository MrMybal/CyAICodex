---
id: example-workflow
title: Example: a shared GitHub checklist
description: Share a publication checklist and a reusable logo reference.
section: Library
order: 18
revision: 3
parent: skills
kind: guide
previous: mcp
next: assistant
---

## Reuse a reviewed procedure {#content}

**Goal:** make a publication checklist available to a client working on a specific project.

**Prerequisites:** an open library, a configured MCP client and the bundled GitHub checklist or your own procedure. This tutorial does not publish anything to GitHub.

```steps
{
  "items": [
    {
      "title": "Prepare the project",
      "body": "In **Projects & types**, create the type “Web application”, then a project “Demo” associated with that type.",
      "result": "Demo shows Web application as its project type."
    },
    {
      "title": "Adapt the checklist",
      "body": "Open the GitHub checklist, adapt it to your process and review it. Choose **Specific project > Demo**, then **Published**, and save.",
      "result": "The record appears among Demo’s published resources."
    },
    {
      "title": "Set the client context",
      "body": "Configure a read-only connection associated with Demo. Enable **Include global** if the procedure also uses common instructions. Reconnect the client.",
      "result": "`get_context` returns Demo and your chosen access settings."
    },
    {
      "title": "Try retrieval",
      "body": "Ask the client to read this checklist, inspect the planned changes for your project and present its review without publishing.",
      "result": "The response uses the saved checklist. If it is missing, check [scope and state](doc:troubleshooting#missing-resource)."
    }
  ]
}
```

## Add a logo reference {#image-reference}

To apply the same pattern to an image, [import the approved original](doc:images#content). Specify the CY mark and transparency to preserve, then publish in the project's scope. Ask the client to read the rules and original before proposing a variant. The downloaded original should remain identical to the imported file; a visual variant becomes a new resource.

## Improve the procedure {#improve}

After a trial, edit the record and check its [history](doc:history#content). For an MCP edit, explicitly authorize saving and give write access only to the intended connection. Updates use the current version; after a conflict, read again and compare before saving.

A checklist guides review of the actual files and artifacts. It does not guarantee leak-free publishing or give blanket permission to push or publish.
