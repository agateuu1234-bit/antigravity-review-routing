#!/usr/bin/env python3
"""Deterministically assemble GEMINI.md, AGENTS.codex.md, and AGENTS.omp.md from COMMON_RULES.md + overlays."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

AGY_MAX_BYTES = 24 * 1024
# Keep headroom below Codex's 32 KiB project_doc_max_bytes for optional agc adapter managed blocks.
CODEX_BASE_MAX_BYTES = 28 * 1024
OMP_MAX_BYTES = 32 * 1024


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:12]


def _sha256(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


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


def _check_deployed(entries: list[tuple[Path, str]], deployed_map: dict[str, Path]) -> int:
    out_of_sync = []
    for out_path, expected in entries:
        target = deployed_map[out_path.name]
        exp_sha = _sha256_bytes(expected.encode("utf-8"))
        if not target.exists():
            print(f"MISSING     {out_path.name} -> {target} (expected {exp_sha})")
            out_of_sync.append(out_path.name)
            continue
        actual_sha = _sha256_bytes(target.read_bytes())
        if actual_sha != exp_sha:
            print(f"OUT_OF_SYNC {out_path.name} -> {target} (repo={exp_sha}, deployed={actual_sha})")
            out_of_sync.append(out_path.name)
        else:
            print(f"MATCH       {out_path.name} -> {target} ({exp_sha})")
    if out_of_sync:
        raise SystemExit(f"DEPLOYED_DRIFT: {out_of_sync}")
    print("OK: deployed global entries match repo-generated files")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Verify repo-generated entries (default when no flag given)")
    mode.add_argument("--write", action="store_true", help="Regenerate repo-derived entries from SSOT + overlays")
    mode.add_argument("--check-deployed", action="store_true", help="Compare repo-generated entries against live global targets")
    parser.add_argument("--agy-target", type=Path, default=Path.home() / ".gemini/config/GEMINI.md")
    parser.add_argument("--codex-target", type=Path, default=Path.home() / ".codex/AGENTS.md")
    parser.add_argument("--omp-target", type=Path, default=Path.home() / ".omp/agent/AGENTS.md")
    args = parser.parse_args()

    run_write = args.write
    run_deployed = args.check_deployed
    run_check = args.check or (not run_write and not run_deployed)

    root = args.root.resolve()
    common = root / "COMMON_RULES.md"
    targets = [
        (root / "GEMINI.md", root / "overlays" / "antigravity.md", AGY_MAX_BYTES),
        (root / "AGENTS.codex.md", root / "overlays" / "codex.md", CODEX_BASE_MAX_BYTES),
        (root / "AGENTS.omp.md", root / "overlays" / "omp.md", OMP_MAX_BYTES),
    ]
    rendered: list[tuple[Path, str]] = []
    drifted = []
    for out_path, ov_path, max_bytes in targets:
        content = render_derived(common, ov_path)
        size = len(content.encode("utf-8"))
        if size > max_bytes:
            raise SystemExit(f"ERROR: {out_path.name} ({size} B) exceeds {max_bytes} B limit")
        rendered.append((out_path, content))
        if run_check:
            current = out_path.read_text(encoding="utf-8") if out_path.exists() else None
            if current != content:
                drifted.append(out_path.name)
        elif run_write:
            out_path.write_text(content, encoding="utf-8")
            print(f"WROTE {out_path.name} ({size} bytes)")

    if run_write:
        print(
            "NOTE: --write updates repository files only; Codex (~/.codex/AGENTS.md) and OMP "
            "(~/.omp/agent/AGENTS.md) deployed entries are NOT auto-updated. Copy updated entries and verify with --check-deployed."
        )
    if run_check:
        if drifted:
            raise SystemExit(f"DRIFTED: {drifted}")
        print("OK: derived entries match COMMON_RULES.md + overlays")
    if run_deployed:
        return _check_deployed(
            rendered,
            {
                "GEMINI.md": args.agy_target,
                "AGENTS.codex.md": args.codex_target,
                "AGENTS.omp.md": args.omp_target,
            },
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
