# WDPAPI Docs NA

WDP API documentation snapshot for local reading, search, and agent-assisted analysis.

The main documentation set is stored under [WDPAPI](WDPAPI/) and organized by feature area, including scene initialization, camera control, entity behavior, overlays, layers/models, materials, point clustering, and utility components.

## Documentation Entry

- [WDP API 开发文档目录](WDPAPI/README.md)

## Repository Layout

```text
WDPAPI/                 # Markdown API documents grouped by category
pyproject.toml          # Python project metadata for local tooling
uv.lock                 # Locked Python tooling dependencies
graphify-out/           # Generated knowledge-graph output, ignored by Git
```

## Local Tooling

This repository includes Python project metadata for graph-based documentation analysis.

```powershell
uv sync
```

Generated analysis files are written to `graphify-out/` and are intentionally ignored so the repository stays focused on source documentation.

## Source Metadata

- Source site: `https://wdpapidoc.51aes.com/apifunc/wdpapi`
- Snapshot date: `2026-05-25`
- Document version: `2.3.0`
- SDK: `WDP API`

See [WDPAPI/README.md](WDPAPI/README.md) for the full category index and API document list.