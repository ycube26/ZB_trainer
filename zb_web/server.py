"""Zero-dependency local HTTP & JSON API server for ZB Coach."""

from __future__ import annotations

import json
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

from zb_engine import (
    AlgParseError,
    compute_weakness,
    generate_setup_scramble,
    invert_algorithm,
    load_catalog,
    pick_next_case,
)

from .storage import ProgressStore

PROJECT_ROOT = Path(__file__).resolve().parent.parent
STATIC_DIR = (Path(__file__).resolve().parent / "static").resolve()
MAX_BODY_BYTES = 65536
APP_VERSION = "0.2.0"

_MIME_TYPES: dict[str, str] = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".svg": "image/svg+xml",
    ".png": "image/png",
}


class _PayloadTooLargeError(Exception):
    pass


class ZBWebServer(ThreadingHTTPServer):
    """Threaded HTTP server carrying the ZB catalog and SQLite ProgressStore."""

    allow_reuse_address = True

    def __init__(
        self,
        server_address: tuple[str, int],
        handler_class: type[BaseHTTPRequestHandler],
        catalog: dict,
        store: ProgressStore,
        quiet: bool = False,
    ) -> None:
        self.catalog = catalog
        self.case_index: dict[str, dict] = {c["id"]: c for c in catalog["cases"]}
        self.store = store
        self.quiet = quiet
        super().__init__(server_address, handler_class)


def _active_alg(case: dict, prog: dict | None) -> str:
    if prog and prog.get("custom_alg"):
        return prog["custom_alg"]
    algs = case["algorithms"]
    idx = int(prog["preferred_alg_idx"]) if prog else 0
    if 0 <= idx < len(algs):
        return algs[idx]
    return algs[0]


def _enrich_case(case: dict, prog: dict | None, global_avg_ms: float | None) -> dict:
    clean_prog = prog or {
        "case_id": case["id"],
        "attempts": 0,
        "successes": 0,
        "confidence": 0,
        "preferred_alg_idx": 0,
        "custom_alg": "",
        "notes": "",
        "first_learned": None,
        "last_practiced": None,
        "recent_times": [],
        "avg_time_ms": None,
    }
    metrics = compute_weakness(clean_prog, global_avg_ms=global_avg_ms)
    return {
        **case,
        "progress": clean_prog,
        "metrics": metrics,
        "active_alg": _active_alg(case, clean_prog),
    }


class ZBRequestHandler(BaseHTTPRequestHandler):
    """HTTP handler serving static assets, local PNG diagrams, and the ZB JSON API."""

    server: ZBWebServer

    def log_message(self, format: str, *args) -> None:
        if not self.server.quiet:
            super().log_message(format, *args)

    def _send_security_headers(self, cache_control: str | None = None) -> None:
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "no-referrer")
        if cache_control:
            self.send_header("Cache-Control", cache_control)

    def _send_json(self, status: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self._send_security_headers(cache_control="no-store")
        self.end_headers()
        self.wfile.write(body)

    def _send_file(self, base_dir: Path, rel_path: str, cache_control: str | None = None) -> None:
        resolved = (base_dir / rel_path).resolve()
        if not resolved.is_relative_to(base_dir):
            self._send_json(HTTPStatus.FORBIDDEN, {"error": "Forbidden"})
            return
        if not resolved.is_file():
            self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})
            return
        content_type = _MIME_TYPES.get(resolved.suffix.lower(), "application/octet-stream")
        data = resolved.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self._send_security_headers(cache_control=cache_control)
        self.end_headers()
        self.wfile.write(data)

    def _read_json_body(self) -> dict:
        raw_len = self.headers.get("Content-Length", "0")
        try:
            length = int(raw_len)
        except ValueError as exc:
            raise ValueError("Invalid Content-Length header.") from exc
        if length < 0:
            raise ValueError("Negative Content-Length header.")
        if length > MAX_BODY_BYTES:
            raise _PayloadTooLargeError(f"Request body exceeds {MAX_BODY_BYTES} bytes.")
        raw = self.rfile.read(length) if length > 0 else b"{}"
        data = json.loads(raw.decode("utf-8"))
        if not isinstance(data, dict):
            raise ValueError("JSON request body must be an object.")
        return data

    def _build_enriched_list(
        self,
        type_filter: str = "",
        groups: set[str] | None = None,
        subgroups: set[str] | None = None,
        statuses: set[str] | None = None,
        query: str = "",
    ) -> tuple[list[dict], dict[str, dict], float | None]:
        prog_map = self.server.store.get_all_progress()
        global_avg = self.server.store.get_global_avg_ms()
        tf = type_filter.strip().upper()
        q = query.strip().lower()
        out: list[dict] = []
        metrics_by_id: dict[str, dict] = {}
        for case in self.server.catalog["cases"]:
            if tf and tf != "ALL" and case["type"] != tf:
                continue
            if groups and case["group"] not in groups:
                continue
            if subgroups and case["subgroup"] not in subgroups:
                continue
            enriched = _enrich_case(case, prog_map.get(case["id"]), global_avg)
            if statuses and enriched["metrics"]["status"] not in statuses:
                continue
            if q:
                haystack = " ".join(
                    [
                        case["id"],
                        case["name"],
                        case["group"],
                        case["subgroup"],
                        enriched["active_alg"],
                        " ".join(case["algorithms"]),
                        enriched["progress"]["notes"],
                    ]
                ).lower()
                if q not in haystack:
                    continue
            out.append(enriched)
            metrics_by_id[case["id"]] = enriched["metrics"]
        return out, metrics_by_id, global_avg

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = unquote(parsed.path)

        if path == "/" or path == "/index.html":
            self._send_file(STATIC_DIR, "index.html")
            return

        if path.startswith("/static/"):
            rel = path[len("/static/") :]
            if not rel:
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})
                return
            self._send_file(STATIC_DIR, rel)
            return

        if path == "/api/health":
            self._send_json(
                HTTPStatus.OK,
                {
                    "status": "ok",
                    "version": APP_VERSION,
                    "total_cases": len(self.server.catalog["cases"]),
                },
            )
            return

        if path == "/api/catalog":
            qs = parse_qs(parsed.query)
            type_f = qs.get("type", [""])[0]
            group_f = {g for g in qs.get("group", []) if g and g != "all"}
            subgroup_f = {s for s in qs.get("subgroup", []) if s and s != "all"}
            status_f = {st for st in qs.get("status", []) if st and st != "all"}
            q_f = qs.get("q", [""])[0]
            cases, _, _ = self._build_enriched_list(
                type_filter=type_f,
                groups=group_f or None,
                subgroups=subgroup_f or None,
                statuses=status_f or None,
                query=q_f,
            )
            self._send_json(
                HTTPStatus.OK,
                {
                    "meta": self.server.catalog["meta"],
                    "cases": cases,
                },
            )
            return

        if path == "/api/dashboard":
            self._send_json(
                HTTPStatus.OK,
                self.server.store.get_dashboard(self.server.catalog),
            )
            return

        self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})

    def do_POST(self) -> None:
        path = unquote(urlparse(self.path).path)
        try:
            body = self._read_json_body()
        except _PayloadTooLargeError as exc:
            self._send_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, {"error": str(exc)})
            return
        except (json.JSONDecodeError, UnicodeDecodeError, ValueError) as exc:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
            return

        try:
            if path == "/api/drill/next":
                case_id = body.get("case_id")
                random_auf = bool(body.get("random_auf", False))
                seed = int(body["seed"]) if body.get("seed") is not None else None

                if case_id:
                    base = self.server.case_index.get(str(case_id))
                    if base is None:
                        self._send_json(HTTPStatus.NOT_FOUND, {"error": f"Unknown case_id: {case_id}"})
                        return
                    prog = self.server.store.get_case_progress(base["id"])
                    global_avg = self.server.store.get_global_avg_ms()
                    chosen = _enrich_case(base, prog, global_avg)
                    pool_size = 1
                else:
                    type_f = str(body.get("type", "all"))
                    groups = {str(g) for g in (body.get("groups") or []) if g}
                    subgroups = {str(s) for s in (body.get("subgroups") or []) if s}
                    statuses = {str(st) for st in (body.get("statuses") or []) if st}
                    order = str(body.get("order", "weighted"))
                    exclude_id = str(body["exclude_id"]) if body.get("exclude_id") else None
                    pool, metrics_by_id, _ = self._build_enriched_list(
                        type_filter=type_f,
                        groups=groups or None,
                        subgroups=subgroups or None,
                        statuses=statuses or None,
                    )
                    if not pool:
                        self._send_json(
                            HTTPStatus.NOT_FOUND,
                            {"error": "No cases match the selected filters."},
                        )
                        return
                    chosen = pick_next_case(
                        pool,
                        metrics_by_id,
                        order=order,
                        exclude_id=exclude_id,
                        seed=seed,
                    )
                    assert chosen is not None
                    pool_size = len(pool)

                scramble = generate_setup_scramble(
                    chosen["active_alg"], random_auf=random_auf, seed=seed
                )
                self._send_json(
                    HTTPStatus.OK,
                    {
                        "case": chosen,
                        "scramble": scramble,
                        "pool_size": pool_size,
                    },
                )
                return

            if path == "/api/attempts":
                case_id = str(body.get("case_id", "")).strip()
                base = self.server.case_index.get(case_id)
                if base is None:
                    raise ValueError(f"Unknown case_id: {case_id!r}")
                if "success" not in body or not isinstance(body["success"], bool):
                    raise ValueError("'success' must be a boolean.")
                time_ms = body.get("time_ms")
                confidence = body.get("confidence")
                auf = str(body.get("auf", ""))
                prog = self.server.store.record_attempt(
                    case_id=case_id,
                    success=body["success"],
                    time_ms=time_ms,
                    confidence=confidence,
                    auf=auf,
                )
                global_avg = self.server.store.get_global_avg_ms()
                enriched = _enrich_case(base, prog, global_avg)
                self._send_json(HTTPStatus.CREATED, {"case": enriched})
                return

            if path == "/api/cases/prefs":
                case_id = str(body.get("case_id", "")).strip()
                base = self.server.case_index.get(case_id)
                if base is None:
                    raise ValueError(f"Unknown case_id: {case_id!r}")
                custom_alg = body.get("custom_alg")
                if custom_alg is not None:
                    custom_alg = str(custom_alg).strip()
                    if custom_alg:
                        # Validate custom algorithm so broken tokens return 400.
                        invert_algorithm(custom_alg)
                pref_idx = body.get("preferred_alg_idx")
                if pref_idx is not None:
                    idx_int = int(pref_idx)
                    if idx_int < 0 or idx_int >= len(base["algorithms"]):
                        raise ValueError("preferred_alg_idx is out of range for this case.")
                    pref_idx = idx_int
                prog = self.server.store.update_case_prefs(
                    case_id=case_id,
                    confidence=body.get("confidence"),
                    preferred_alg_idx=pref_idx,
                    custom_alg=custom_alg,
                    notes=body.get("notes"),
                )
                global_avg = self.server.store.get_global_avg_ms()
                enriched = _enrich_case(base, prog, global_avg)
                scramble = generate_setup_scramble(enriched["active_alg"], random_auf=False)
                self._send_json(HTTPStatus.OK, {"case": enriched, "scramble": scramble})
                return

            self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})
        except (AlgParseError, ValueError, TypeError) as exc:
            self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
        except Exception:
            self._send_json(HTTPStatus.INTERNAL_SERVER_ERROR, {"error": "Internal server error"})


def create_server(
    host: str = "127.0.0.1",
    port: int = 8766,
    db_path: Path | str | None = None,
    quiet: bool = False,
) -> ZBWebServer:
    catalog = load_catalog(PROJECT_ROOT)
    store = ProgressStore(db_path=db_path)
    return ZBWebServer((host, port), ZBRequestHandler, catalog=catalog, store=store, quiet=quiet)


def run_server(
    host: str = "127.0.0.1",
    port: int = 8766,
    open_browser: bool = False,
    db_path: Path | str | None = None,
) -> None:
    server = create_server(host=host, port=port, db_path=db_path, quiet=False)
    actual_host, actual_port = server.server_address[:2]
    url = f"http://{actual_host}:{actual_port}/"
    print(f"ZB Coach web app running at {url}")
    print("Press Ctrl+C to stop.")
    if open_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping ZB Coach web server.")
    finally:
        server.server_close()
