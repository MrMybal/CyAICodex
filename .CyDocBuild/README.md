# Documentation build workspace

This directory contains authoring sources and build tools, never installed with the reader.

From the application root, with Node.js 22+ and Python 3.11+:

```powershell
npm ci --prefix .CyDocBuild
npm --prefix .CyDocBuild run build
npm --prefix .CyDocBuild run check
```

Both commands regenerate `Documentation/`; `check` is not read-only. `Build-App.ps1` runs the same build before packaging, and the PyInstaller spec copies the complete reader next to the executable. `Build-Installer.ps1` includes that folder. No Node/Python toolchain is required for the installed manual.

- `manual/en` is the original; `manual/fr` is the complete translation. Preserve page IDs and explicit heading/media IDs. Keep `parent`, `previous`, `next` and `kind` consistent across languages. Increment English `revision` for meaning or navigation changes and update French `sourceRevision` only after translating.
- The tree groups topics; explicit `previous`/`next` defines the learning path independently. An empty direction ends that path. Windows and Linux are installation branches under Quick start; backups and updates are shared daily-use topics. Illustrated articles remain `kind: guide`; the public API is `kind: api`.
- Tutorials use `steps` with translated expected results and optional troubleshooting. Static diagrams carry a purpose description and compile to accessible SVG with text alternatives and in-window enlargement. The application's relationships do not need an interactive graph module.
- `assets` contains reviewed public screenshots, the app logo and license text. Images use the image module; diagrams compile to SVG. No mesh, Three.js, graph, gallery, video or GIF dependency is needed.
- `api-prose.json` owns bilingual MCP descriptions. `export-api.py` reads only public tool declarations from `skills/server.py` with Python AST, emitting neutral records for the public `cydoc/api-import` adapter. It does not import the server or distribute implementations. Add any new parameter description in both languages.
- Explicit `@doc` comments in `skills/documentation.py` use the public `cydoc/extract` adapter. No recursive source scan or SourceFile pages are enabled.
- `reader.html` is an application HTML shell with English metadata and the app icon. Viewer bundles are unmodified. `index-redirect.html` preserves former root URLs and their query/fragment for GitHub Pages.
- `DocAI.md` combines CyDoc’s generated guidance and the app’s public bilingual setup guide; it is outside the human reader and search index.
- `vendor/provenance.json` pins CyDoc **0.2.0**, commit **9837f815cdaa67e3206f68e15d04f4700f040dbf**, its local archive hash and MIT notice. The build checks the archive hash and installed package version before replacing generated data. The npm lockfile pins the archive integrity and dependencies; do not install an unrelated registry package named `cydoc`.
- `.generated` is disposable build input. `internal` holds private work notes and previous integration references; neither is published or installed.

The build validates links and translation revisions; it also checks matching translated anchors. Review actual language quality and inspect browser layout separately. Browser file-origin storage policies can affect bookmarks and reading-position persistence.

To replace the vendor package, obtain the exact upstream commit in a private checkout, read its `ai/README.md`, `ai/UPDATE.md`, `ai/INTEGRATION.md` and `ai/AUTHORING.md`, then run `npm ci` and `npm pack` there. Copy the resulting archive and MIT notice into `vendor/`, update provenance, and install from **inside** this workspace with `npm install --save-dev ./vendor/<archive>.tgz`. Commit the package and lockfile together. The exported reader uses the stock CyDoc scripts; `reader.html` only supplies the application identity.

The documentation build also packages `integrations/skills/cyaicodex` with the standard-library helper `tools/package_agent_skill.py`. The ZIP, raw SKILL.md and checksums are sidecar downloads in `Documentation/AgentSkills/`, outside the human navigation/search. Application builds copy these with the complete manual; existing released installers are not retroactively modified.
