"""Offline parser and JSON catalog builder for ZBLL and ZBLS Markdown sheets."""

from __future__ import annotations

import json
import re
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DOC_DIR = PROJECT_ROOT / "doc"
DEFAULT_CATALOG_PATH = PROJECT_ROOT / "data" / "zb_catalog.json"

_ZBLL_SUBCASE_RE = re.compile(r"^####\s+Subcase\s+(\d+)(?:\s*(?:—|:|-)\s*(.+?))?\s*$")
_ZBLS_CASE_RE = re.compile(r"^###\s+Case\s+(\d+)\s*$")
_ZBLS_ORIENT_RE = re.compile(r"^####\s+Orientation:\s+(.+?)\s*$")
_LEADING_BRACKET_AUF_RE = re.compile(r"^(\[U[2']?\])\s*")
_LEADING_PAREN_AUF_RE = re.compile(r"^(\(U[2']?\))\s*")


def _clean_text(text: str) -> str:
    cleaned = (
        text.replace("\u2019", "'")
        .replace("\u2018", "'")
        .replace("\xa0", " ")
        .replace("\u200c", "")
    )
    return re.sub(r"\s+", " ", cleaned).strip()


def _extract_leading_auf(alg: str, pattern: re.Pattern[str]) -> str:
    match = pattern.match(alg)
    return match.group(1) if match else ""


def parse_zbll_markdown(path: Path) -> list[dict]:
    """Parse ``doc/ZBLL_algo.md`` into structured ZBLL case records."""
    cases: list[dict] = []
    group = ""
    subgroup = ""
    subgroup_code = ""
    current: dict | None = None

    def _flush() -> None:
        nonlocal current
        if current is not None:
            if current["algorithms"]:
                current["auf_hint"] = _extract_leading_auf(
                    current["algorithms"][0], _LEADING_BRACKET_AUF_RE
                )
            cases.append(current)
            current = None

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if line.startswith("## Set "):
            _flush()
            group = _clean_text(line[len("## Set ") :])
        elif line.startswith("### "):
            _flush()
            subgroup = _clean_text(line[len("### ") :])
            subgroup_code = subgroup.split(":", 1)[0].strip()
        elif (m := _ZBLL_SUBCASE_RE.match(line)) is not None:
            _flush()
            subcase = int(m.group(1))
            custom_label = _clean_text(m.group(2)) if m.group(2) else ""
            label = custom_label or f"Subcase {subcase}"
            case_id = f"ZBLL:{group}:{subgroup_code}:{subcase}"
            current = {
                "id": case_id,
                "type": "ZBLL",
                "group": group,
                "subgroup": subgroup,
                "subgroup_code": subgroup_code,
                "subcase": subcase,
                "name": f"{subgroup_code} — {label}",
                "label": label,
                "auf_hint": "",
                "algorithms": [],
            }
        elif current is not None and line.startswith("- "):
            alg = _clean_text(line[2:])
            if alg:
                current["algorithms"].append(alg)

    _flush()
    return cases


def parse_zbls_markdown(path: Path) -> list[dict]:
    """Parse ``doc/ZBLS_algo.md`` into structured ZBLS case records."""
    cases: list[dict] = []
    group = ""
    group_slug = ""
    case_num = 0
    subgroup = ""
    subgroup_code = ""
    current: dict | None = None

    def _flush() -> None:
        nonlocal current
        if current is not None:
            if current["algorithms"]:
                current["auf_hint"] = _extract_leading_auf(
                    current["algorithms"][0], _LEADING_PAREN_AUF_RE
                )
            cases.append(current)
            current = None

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if line.startswith("## "):
            _flush()
            heading = _clean_text(line[len("## ") :])
            if " — " in heading:
                group = heading.split(" — ", 1)[0].strip()
            elif " - " in heading:
                group = heading.split(" - ", 1)[0].strip()
            else:
                group = heading
            group_slug = group.replace(" ", "")
        elif (m := _ZBLS_CASE_RE.match(line)) is not None:
            _flush()
            case_num = int(m.group(1))
            subgroup = f"Case {case_num}"
            subgroup_code = f"Case{case_num}"
        elif (m := _ZBLS_ORIENT_RE.match(line)) is not None:
            _flush()
            orient = _clean_text(m.group(1))
            case_id = f"ZBLS:{group_slug}:{case_num}:{orient}"
            current = {
                "id": case_id,
                "type": "ZBLS",
                "group": group,
                "subgroup": subgroup,
                "subgroup_code": subgroup_code,
                "subcase": case_num,
                "name": f"{group} Case {case_num} — {orient}",
                "label": orient,
                "auf_hint": "",
                "algorithms": [],
            }
        elif current is not None and line.startswith("- "):
            alg = _clean_text(line[2:])
            if alg:
                current["algorithms"].append(alg)

    _flush()
    return cases


def _summarize_groups(cases: list[dict]) -> list[dict]:
    groups: list[dict] = []
    index: dict[str, dict] = {}
    for case in cases:
        gname = case["group"]
        entry = index.get(gname)
        if entry is None:
            entry = {
                "group": gname,
                "count": 0,
                "subgroups": [],
                "_sub_seen": set(),
            }
            index[gname] = entry
            groups.append(entry)
        entry["count"] += 1
        sg = case["subgroup"]
        if sg not in entry["_sub_seen"]:
            entry["_sub_seen"].add(sg)
            entry["subgroups"].append(sg)
    for entry in groups:
        entry.pop("_sub_seen", None)
    return groups


def build_catalog(
    project_root: Path | None = None,
    write_json: bool = True,
) -> dict:
    """Build and validate the structured ZB catalog from Markdown sheets."""
    root = Path(project_root) if project_root is not None else PROJECT_ROOT
    doc_dir = root / "doc"
    zbll_cases = parse_zbll_markdown(doc_dir / "ZBLL_algo.md")
    zbls_cases = parse_zbls_markdown(doc_dir / "ZBLS_algo.md")
    all_cases = zbll_cases + zbls_cases

    seen_ids: set[str] = set()
    empty_algs: list[str] = []
    for case in all_cases:
        cid = case["id"]
        if cid in seen_ids:
            raise ValueError(f"Duplicate case ID detected: {cid}")
        seen_ids.add(cid)
        if not case["algorithms"]:
            empty_algs.append(cid)

    if empty_algs:
        raise ValueError(f"Cases missing algorithms: {empty_algs[:10]}")

    catalog = {
        "meta": {
            "counts": {
                "total": len(all_cases),
                "zbll": len(zbll_cases),
                "zbls": len(zbls_cases),
                "zbll_algs": sum(len(c["algorithms"]) for c in zbll_cases),
                "zbls_algs": sum(len(c["algorithms"]) for c in zbls_cases),
            },
            "zbll_groups": _summarize_groups(zbll_cases),
            "zbls_groups": _summarize_groups(zbls_cases),
        },
        "cases": all_cases,
    }

    if write_json:
        out_path = root / "data" / "zb_catalog.json"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(
            json.dumps(catalog, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
    return catalog


def load_catalog(project_root: Path | None = None) -> dict:
    """Load ``data/zb_catalog.json``, building it offline if it does not exist."""
    root = Path(project_root) if project_root is not None else PROJECT_ROOT
    catalog_path = root / "data" / "zb_catalog.json"
    if not catalog_path.is_file():
        return build_catalog(project_root=root, write_json=True)
    return json.loads(catalog_path.read_text(encoding="utf-8"))
