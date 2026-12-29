#!/usr/bin/env python3
"""CLI launcher for the unified offline-first ZB Coach."""

from __future__ import annotations

import argparse
import json
import sys

from zb_engine import build_catalog, export_static_site, load_catalog
from zb_web import ProgressStore, run_server


def main() -> None:
    parser = argparse.ArgumentParser(
        description="ZB Coach — Offline ZBLL (493) & ZBLS (305) trainer and catalog"
    )
    parser.add_argument("--web", action="store_true", help="Launch the local ZB Coach web app")
    parser.add_argument("--host", default="127.0.0.1", help="Web server bind address (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8766, help="Web server port (default: 8766)")
    parser.add_argument("--no-open", action="store_true", help="Do not open browser automatically")
    parser.add_argument("--db", default=None, help="Optional custom SQLite progress DB path")
    parser.add_argument(
        "--build-catalog",
        action="store_true",
        help="Rebuild data/zb_catalog.json from doc/ZBLL_algo.md and doc/ZBLS_algo.md",
    )
    parser.add_argument(
        "--export-static",
        nargs="?",
        const="dist",
        default=None,
        metavar="DIR",
        help="Export a static, zero-backend web bundle for GitHub Pages (default: dist)",
    )
    parser.add_argument("--stats", action="store_true", help="Print progress summary as JSON")

    args = parser.parse_args()

    if len(sys.argv) == 1:
        parser.print_help()
        return

    if args.build_catalog:
        catalog = build_catalog(write_json=True)
        c = catalog["meta"]["counts"]
        print(
            f"Built data/zb_catalog.json: {c['total']} cases "
            f"({c['zbll']} ZBLL / {c['zbll_algs']} algs, "
            f"{c['zbls']} ZBLS / {c['zbls_algs']} algs)"
        )

    if args.export_static is not None:
        info = export_static_site(output_dir=args.export_static)
        kb = info["bytes"] / 1024
        print(
            f"Exported static site to {info['output_dir']}: "
            f"{info['cases']} cases ({kb:.0f} KB)"
        )
        print(f"Preview locally: python3 -m http.server -d {info['output_dir']} 8000")

    if args.stats:
        catalog = load_catalog()
        store = ProgressStore(db_path=args.db)
        print(json.dumps(store.get_dashboard(catalog)["summary"], indent=2))

    if args.web:
        run_server(
            host=args.host,
            port=args.port,
            open_browser=not args.no_open,
            db_path=args.db,
        )


if __name__ == "__main__":
    main()
