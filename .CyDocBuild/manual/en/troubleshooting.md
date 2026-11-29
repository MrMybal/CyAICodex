---
id: troubleshooting
title: Troubleshooting
description: Resolve connection, model, image and startup problems.
section: Support
order: 16
revision: 4
kind: guide
previous: ""
next: ""
---

## Troubleshooting {#content}

Expand the matching symptom, perform the check, then retry the original action. Keep the library and its backups while diagnosing the problem.

## The application will not open {#startup}

```details
{"title": "Page unavailable", "body": "**Check:** Server stopped, machine asleep or port 8765 occupied?\n\n**Action:** Start CyAICodex from its launcher or notification icon. Wake the machine; check the intended instance's port.\n\n**Expected result:** Library opens in the browser."}
```

```details
{"title": "“Reopen from icon”", "body": "**Check:** Is the administration session established?\n\n**Action:** Use the shortcut or notification icon. Do not share the temporary launch link.\n\n**Expected result:** The interface allows administration operations."}
```

```details
{"title": "No launch before sign-in", "body": "**Check:** Is startup enabled for the user session?\n\n**Action:** Sign in, then consult [Windows](doc:windows#content) or [Linux](doc:linux#startup).\n\n**Expected result:** The server starts after sign-in; it is not a pre-login service."}
```

## The client cannot see tools {#connection}

```details
{"title": "Configured, but tools missing", "body": "**Check:** Has the client reloaded its configuration?\n\n**Action:** Reconnect MCP or restart the client, then use **Test only** in [Connections](doc:mcp#content).\n\n**Expected result:** The test succeeds and the client lists tools."}
```

```details
{"title": "Missing, rejected or revoked token", "body": "**Check:** Are you using the intended connection?\n\n**Action:** Reconfigure that connection and reconnect the client. Do not paste tokens into support conversations.\n\n**Expected result:** `get_context` responds with the expected scope."}
```

## A Skill or image is missing {#missing-resource}

1. In the app, check that the record is **Published**. Drafts and archives are excluded from MCP.
2. Compare its scope with the connection context using `get_context`. Check the project, its type and **Include global**.
3. Clear category and search filters, then search a few words from the title. Open the matching record.

**Expected result:** `get_skill` or `get_image` returns the intended record. Empty results with a valid context do not necessarily indicate a server failure. See [scope](doc:projects#content) and [search](doc:search#content).

## Saving reports a conflict {#save-conflict}

Another session changed the record. Keep your edits separately, reload the current version and compare before saving. An MCP write uses `expected_version` from the latest read. **Expected result:** the new revision contains the reviewed changes and earlier history remains accessible. See [history](doc:history#content).

## The assistant or an image fails {#assistant}

```details
{"title": "Local client not detected", "body": "**Check and act:** Check installation and native login, then set the executable path. Desktop and CLI can be separate.\n\n**Expected result:** The connector is detected and a text request succeeds."}
```

```details
{"title": "No Ollama models", "body": "**Check and act:** Start Ollama, install a model separately, then check and select it in CyAICodex.\n\n**Expected result:** The model is listed and responds."}
```

```details
{"title": "Image refused", "body": "**Check and act:** Check image format and [limits](doc:images#content), then adapter/model vision in the [provider reference](doc:providers#content).\n\n**Expected result:** Image import or analysis succeeds."}
```

```details
{"title": "API key unavailable on Linux", "body": "**Check and act:** Unlock the session's Secret Service keyring. A Windows-encrypted key needs to be entered again on Linux.\n\n**Expected result:** The provider can use the configured credentials."}
```

## An update fails {#updates}

Keep the CyInstaller engine code and error. A failed check does not mean the application is up to date.

```details
{"title": "Code 5", "body": "**Check and act:** Check network and public release availability, then check again.\n\n**Expected result:** Update metadata is obtained."}
```

```details
{"title": "Code 4", "body": "**Check and act:** Verify the package source; download again from the trusted release. Do not bypass signature or integrity checks.\n\n**Expected result:** The package passes verification."}
```

```details
{"title": "Code 7", "body": "**Check and act:** Save and close clients holding files open before retrying.\n\n**Expected result:** The engine can replace files."}
```

```details
{"title": "Code 10", "body": "**Check and act:** Let the active operation finish, then retry.\n\n**Expected result:** The engine accepts the new operation."}
```

If engine files or installation registration are missing, use the trusted setup's repair action. See [updates and rollback](doc:updates#content) and [backup](doc:backup#full-backup).

## The manual or its images will not display {#manual}

Open `Documentation/Documentation.html` with **all** of `Documentation/DocData` beside it. The HTML alone is insufficient. Repair or reinstall if files are missing. **Expected result:** pages, search and images work without the server or Internet. In-app help links need the application server to launch the browser; the open manual remains independent.

If bookmarks or notes do not persist, check that the browser allows local-file storage and keep the manual at the same location. See [reading controls](doc:language#reader).

## Prepare a support request {#support}

Include the version, system, client, failed step and expected result. The rotating `cyaicodex.log` is in the data folder; `installation.log` is beside that folder. Earlier releases may use `methodes.log`. Share only the relevant redacted excerpt, without the complete library, credentials, launch links or tokens.
