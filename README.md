# vtl-gpl-tract-visualizer (Deprecated)

Deprecated archival copy of an older localhost tract reference renderer helper.

## Scope

This repository contains GPL research/helper code, including copied or transliterated VocalTractLab-style geometry and rendering logic under `src/deprecated_vtl_renderer/`. Treat it as archival research/helper material, not product-runtime code.

## Status

- This repo is intentionally deprecated and archival-only
- Runtime entrypoints in this repo are fail-closed and must not be used as the live helper server
- This repo must not be used as the editable install that powers any active helper runtime
- Neutral naming in the active helper repo does not reduce or erase GPL/VTL provenance obligations

## Archival Scope

- preserves an older copy of the helper code for provenance and archival comparison
- preserves historical GPL lineage context for the helper split
- does not define the canonical runtime instructions
- does not provide a supported live WebSocket runtime entrypoint

## Active Helper

Use the separately maintained active helper repository for any live local helper runtime.

- active repo name: `tract-reference-renderer`
- active public repo: `https://github.com/weihaoyang/tract-reference-renderer`
- consult that repo's own README for current install and run instructions

## Disabled Runtime Commands

Do not use this repo for:

- `py -3 -m pip install -e .`
- `py -3 -m tract_reference_renderer`
- `tract-reference-renderer`

These entrypoints are intentionally disabled so this deprecated repo cannot silently become the active runtime source.

## Historical Protocol Notes

```json
{
  "request_id": "demo-1",
  "current_tract_params": [1.0, -4.75, 0.0, -2.0, -0.07, 0.95, 0.0, -0.1, -0.4, -1.46, 3.5, -1.0, 2.0, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0],
  "render_target": "current"
}
```

## Archival Local Check

```powershell
cd F:\vtl-gpl-tract-visualizer
py -3 scripts/smoke_render.py
```

`smoke_render.py` is archival and file-local only. It imports `deprecated_vtl_renderer` directly and does not make this repo an approved runtime source.

`smoke_ws_client.py` is a historical diagnostic against an already-running helper endpoint. It is not a canonical startup path and should not be treated as a supported runtime entrypoint for this repo.

## Provenance And Licensing

See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md). The legal posture here is intentionally narrow and cautious: this repo should be handled as GPL-derived helper code for local research or tooling workflows. The neutral runtime name does not change the underlying provenance or license obligations.
