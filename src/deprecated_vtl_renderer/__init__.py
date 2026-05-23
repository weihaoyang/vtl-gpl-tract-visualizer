"""Deprecated archival helper package.

This package intentionally fails closed when imported as a general runtime
dependency. Use F:\\tract-reference-renderer as the canonical active helper.
"""

from __future__ import annotations

import inspect
from pathlib import Path


def _allow_archival_local_tools() -> bool:
    allowed_callers = {
        "smoke_render.py",
        "smoke_ws_client.py",
    }
    for frame_info in inspect.stack(context=0)[1:]:
        filename = Path(frame_info.filename).name
        if filename in allowed_callers:
            return True
    return False


if not _allow_archival_local_tools():
    raise RuntimeError(
        "Deprecated helper package import blocked: F:\\vtl-gpl-tract-visualizer is archival only. "
        "Use F:\\tract-reference-renderer as the canonical active helper runtime."
    )

from .renderer import (  # noqa: E402
    DEFAULT_HEIGHT_PX,
    DEFAULT_WIDTH_PX,
    RenderDiagnostics,
    RenderResult,
    render_svg_pair,
    render_tract_svg,
)

__all__ = [
    "DEFAULT_HEIGHT_PX",
    "DEFAULT_WIDTH_PX",
    "RenderDiagnostics",
    "RenderResult",
    "render_svg_pair",
    "render_tract_svg",
]
