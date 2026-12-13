#!/usr/bin/env python3
"""Deterministically assemble GEMINI.md, AGENTS.codex.md, and AGENTS.omp.md from COMMON_RULES.md + overlays."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

AGY_MAX_BYTES = 24 * 1024
CODEX_DOC_MAX_BYTES = 32 * 1024
# Keep headroom below Codex's 32 KiB project_doc_max_bytes for optional agc adapter managed blocks.
CODEX_BASE_MAX_BYTES = 28 * 1024
OMP_MAX_BYTES = 32 * 1024


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:12]


def render_derived(common_path: Path, overlay_path: Path) -> str:
    c_sha = _sha256(common_path)
    o_sha = _sha256(overlay_path)
    header = (
        f"<!-- DO NOT EDIT: deterministically assembled from "
        f"{common_path.name}@{c_sha} + {overlay_path.relative_to(common_path.parent).as_posix()}@{o_sha} -->\n\n"
    )
    return (
        header
        + common_path.read_text(encoding="utf-8").rstrip()
        + "\n\n"
        + overlay_path.read_text(encoding="utf-8").rstrip()
        + "\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()

    root = args.root.resolve()
    common = root / "COMMON_RULES.md"
    targets = [
        (root / "GEMINI.md", root / "overlays" / "antigravity.md", AGY_MAX_BYTES),
        (root / "AGENTS.codex.md", root / "overlays" / "codex.md", CODEX_BASE_MAX_BYTES),
        (root / "AGENTS.omp.md", root / "overlays" / "omp.md", OMP_MAX_BYTES),
    ]
    drifted = []
    for out_path, ov_path, max_bytes in targets:
        content = render_derived(common, ov_path)
        size = len(content.encode("utf-8"))
        if size > max_bytes:
            raise SystemExit(f"ERROR: {out_path.name} ({size} B) exceeds {max_bytes} B limit")
        if args.check:
            current = out_path.read_text(encoding="utf-8") if out_path.exists() else None
            if current != content:
                drifted.append(out_path.name)
        elif args.write:
            out_path.write_text(content, encoding="utf-8")
            print(f"WROTE {out_path.name} ({size} bytes)")
    if args.check:
        if drifted:
            raise SystemExit(f"DRIFTED: {drifted}")
        print("OK: derived entries match COMMON_RULES.md + overlays")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
