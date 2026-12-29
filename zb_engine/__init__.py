"""Core offline catalog, setup-scramble inverter, and weakness scheduler for ZB Coach."""

from .catalog import (
    DEFAULT_CATALOG_PATH,
    DEFAULT_DOC_DIR,
    PROJECT_ROOT,
    build_catalog,
    load_catalog,
    parse_zbll_markdown,
    parse_zbls_markdown,
)
from .cube import (
    BASE_MOVES,
    CORNERS,
    EDGES,
    ROT_X,
    ROT_Y,
    ROT_Z,
    Cube,
    apply_alg,
    extract_stickers,
    setup_state,
)
from .export_static import export_static_site
from .scheduler import compute_weakness, pick_next_case
from .scramble import (
    AUF_OPTIONS,
    AlgParseError,
    format_moves,
    generate_setup_scramble,
    invert_algorithm,
    invert_moves,
    parse_algorithm,
    simplify_adjacent,
)

__all__ = [
    "AUF_OPTIONS",
    "AlgParseError",
    "BASE_MOVES",
    "CORNERS",
    "Cube",
    "DEFAULT_CATALOG_PATH",
    "DEFAULT_DOC_DIR",
    "EDGES",
    "PROJECT_ROOT",
    "ROT_X",
    "ROT_Y",
    "ROT_Z",
    "apply_alg",
    "build_catalog",
    "compute_weakness",
    "export_static_site",
    "extract_stickers",
    "format_moves",
    "generate_setup_scramble",
    "invert_algorithm",
    "invert_moves",
    "load_catalog",
    "parse_algorithm",
    "parse_zbll_markdown",
    "parse_zbls_markdown",
    "pick_next_case",
    "setup_state",
    "simplify_adjacent",
]
