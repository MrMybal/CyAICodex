---
id: changelog
title: Changelog
section: Daily use
order: 270
revision: 6
description: User-visible changes in released versions.
parent: updates
kind: guide
previous: updates
next: ""
---

## Released versions {#content}

## 0.10.0 {#v0-10-0}

- Adopt CyInstaller signed releases, update windows, startup confirmation and rollback.
- Preserve the existing library and migrate from the legacy installer through a trusted offline setup after preparing an occupied destination.
- Propose the CyAICodex folder, allow another installation location and document data-preserving relocation without renaming managed installations.
- Include the updated CyDoc 0.2.0 English/French manual while reusing the validated application binaries.

## 0.9.1 {#v0-9-1}

- Update the bundled CyDoc reader with header search, Ctrl+K, hierarchical navigation, title descriptions, themes and reading-position restoration.
- Provide complete English and French user guides and public MCP/Python help references, with localized screenshots and diagrams.
- Keep assistant guidance separate in DocAI.md and exclude documentation build files from the installed manual.
- Install Documentation/Documentation.html beside the executable and preserve existing chapter links and help entry points.

## 0.9.0 {#v0-9-0}

- Migrate the full English/French documentation to the bundled CyDoc file reader.
- Open offline help from Documentation, contextual help, F1, the tray or --open-help, without a documentation web server.
- Keep chapter IDs and compatible legacy links; add image zoom and in-window enlargement.


## 0.8.0 {#v0-8-0}

- Add a complete offline Documentation section in English and French, with English as the default.
- Twenty searchable chapters cover Skills, images, projects, MCP setup, providers, permissions, backups, updates and troubleshooting.
- Bundle English/French screenshots and accessible diagrams; open the manual separately or print the selected chapter.
- Include the AGPL v3 license in the installer and installed application.


## 0.7.1 {#v0-7-1}

- Provide client-specific setup guidance through the read-only get_setup_guide MCP tool.
- Download an English or French Markdown guide from Connections to share with an AI before connecting it.
- Publish guide discovery links in /mcp-info, with verification and troubleshooting steps.


## 0.7.0 {#v0-7-0}

- Rename the library's methods to Skills, with English source folders and script filenames.
- Provide the GitHub privacy starter skill in both English and French. Preserve existing adaptations and add only the missing language.
- Add search_skills, get_skill, create_skill and update_skill MCP tools, retaining the previous names for existing clients.
- Consolidate version notes in this changelog. English remains the default interface language; French is available.

## 0.6.3 {#v0-6-3}

- Default to English while preserving saved language preferences.
- Add an English repository overview and separate French documentation.

## 0.6.2 {#v0-6-2}

- Install shared application components once instead of extracting them into Temp at each launch.

## 0.6.1 {#v0-6-1}

- Add a GitHub publication checklist example.

## 0.6.0 {#v0-6-0}

- Add the Windows installer, integrated MCP transport and GitHub release updates.

## 0.5.0 {#v0-5-0}

- Add Antigravity, Command Code, CodeBuddy, OpenRouter and LM Studio connectors.
- Include the existing local library, project scopes, image references, assistant, Windows tray and bilingual interface.

Older release notes remain available in Git history.
