# vtl-gpl-tract-visualizer (Deprecated)

Deprecated archival copy of the localhost tract reference renderer helper.

## Scope

This repository contains GPL research/helper code, including copied or transliterated VocalTractLab-style geometry and rendering logic under `src/deprecated_vtl_renderer/`. Treat it as archival research/helper material, not product-runtime code.

## Status

- Canonical active helper repo: `F:\tract-reference-renderer`
- This repo is intentionally deprecated
- Runtime entrypoints in this repo are fail-closed and must not be used as the live helper server
- Neutral naming in the active helper repo does not reduce or erase GPL/VTL provenance obligations

## What It Does

- preserves an older copy of the helper code for provenance and archival comparison
- should not be used as the active WebSocket helper server
- should not be used as the editable install that powers the active helper runtime
- accepts JSON requests with:
  - `request_id: string`
  - `current_tract_params: array[19]`
  - `target_tract_params?: array[19]`
  - `render_target?: "current" | "target" | "both"`
- returns JSON with:
  - `request_id`
  - `status: "ok" | "error"`
  - `current_svg?`
  - `target_svg?`
  - `width_px`
  - `height_px`
  - `diagnostics?`
  - `error?`

## Use The Active Helper

```powershell
cd F:\tract-reference-renderer
py -3 -m pip install -e .
py -3 -m vtl_renderer
```

Optional host/port override in the active helper:

```powershell
$env:TRACT_RENDERER_HOST = "127.0.0.1"
$env:TRACT_RENDERER_PORT = "8876"
py -3 -m vtl_renderer
```

## Deprecated Local Repo Commands

Do not use this repo for:

- `py -3 -m pip install -e .`
- `py -3 -m vtl_renderer`
- `tract-reference-renderer`

These entrypoints are intentionally disabled so this deprecated repo cannot silently become the active runtime source.

## Historical Protocol

```json
{
  "request_id": "demo-1",
  "current_tract_params": [1.0, -4.75, 0.0, -2.0, -0.07, 0.95, 0.0, -0.1, -0.4, -1.46, 3.5, -1.0, 2.0, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0],
  "render_target": "current"
}
```

## Smoke Test

```powershell
cd F:\vtl-gpl-tract-visualizer
py -3 scripts/smoke_render.py
```

`smoke_render.py` is archival and file-local only. It imports `deprecated_vtl_renderer` directly and does not make this repo an approved runtime source.

## Provenance And Licensing

See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md). The legal posture here is intentionally narrow and cautious: this repo should be handled as GPL-derived helper code for local research or tooling workflows. The neutral runtime name does not change the underlying provenance or license obligations.
