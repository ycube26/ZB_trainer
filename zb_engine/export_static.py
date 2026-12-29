"""Export a self-contained static web build of ZB Coach for GitHub Pages."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from .catalog import PROJECT_ROOT, load_catalog


def export_static_site(
    output_dir: Path | str | None = None,
    project_root: Path = PROJECT_ROOT,
) -> dict:
    """Build a static, zero-backend bundle suitable for GitHub Pages (``dist/``)."""
    root = Path(project_root).resolve()
    out = Path(output_dir).resolve() if output_dir is not None else (root / "dist")
    static_src = root / "zb_web" / "static"
    catalog = load_catalog(root)

    if out.exists():
        shutil.rmtree(out)
    (out / "static").mkdir(parents=True, exist_ok=True)
    (out / "data").mkdir(parents=True, exist_ok=True)

    # Compact JSON catalog for faster browser load.
    (out / "data" / "zb_catalog.json").write_text(
        json.dumps(catalog, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )

    # Copy frontend assets (including client-side SVG cube renderer).
    for filename in ("styles.css", "cube_svg.js", "static_api.js", "app.js"):
        shutil.copy2(static_src / filename, out / "static" / filename)

    # Rewrite index.html to use subpath-safe relative URLs and enable static mode.
    html = (static_src / "index.html").read_text(encoding="utf-8")
    html = html.replace('href="/static/styles.css"', 'href="static/styles.css"')
    html = html.replace(
        '<script src="/static/cube_svg.js"></script>',
        '<script src="static/cube_svg.js"></script>',
    )
    html = html.replace(
        '<script src="/static/app.js"></script>',
        '<script>window.ZB_STATIC_MODE = true;</script>\n'
        '  <script src="static/static_api.js"></script>\n'
        '  <script src="static/app.js"></script>',
    )
    html = html.replace("Offline Trainer", "Web Trainer")
    (out / "index.html").write_text(html, encoding="utf-8")

    # Prevent GitHub Pages Jekyll processing.
    (out / ".nojekyll").write_text("", encoding="utf-8")

    total_bytes = sum(p.stat().st_size for p in out.rglob("*") if p.is_file())
    return {
        "output_dir": str(out),
        "cases": len(catalog["cases"]),
        "bytes": total_bytes,
    }
