"""Zero-dependency 3×3 Rubik's Cube permutation/orientation group and sticker extractor."""

from __future__ import annotations

from dataclasses import dataclass

from .scramble import parse_algorithm


@dataclass(frozen=True)
class Cube:
    """3×3 cube state represented by corner/edge permutations and orientations."""

    cp: tuple[int, ...] = tuple(range(8))
    co: tuple[int, ...] = (0,) * 8
    ep: tuple[int, ...] = tuple(range(12))
    eo: tuple[int, ...] = (0,) * 12

    def compose(self, other: Cube) -> Cube:
        return Cube(
            cp=tuple(self.cp[other.cp[i]] for i in range(8)),
            co=tuple((self.co[other.cp[i]] + other.co[i]) % 3 for i in range(8)),
            ep=tuple(self.ep[other.ep[i]] for i in range(12)),
            eo=tuple((self.eo[other.ep[i]] + other.eo[i]) % 2 for i in range(12)),
        )

    def inverse(self) -> Cube:
        inv_cp, inv_co = [0] * 8, [0] * 8
        for i in range(8):
            c = self.cp[i]
            inv_cp[c] = i
            inv_co[c] = (-self.co[i]) % 3
        inv_ep, inv_eo = [0] * 12, [0] * 12
        for i in range(12):
            e = self.ep[i]
            inv_ep[e] = i
            inv_eo[e] = self.eo[i]
        return Cube(tuple(inv_cp), tuple(inv_co), tuple(inv_ep), tuple(inv_eo))


BASE_MOVES: dict[str, Cube] = {
    "U": Cube((3, 0, 1, 2, 4, 5, 6, 7), (0,) * 8, (3, 0, 1, 2, 4, 5, 6, 7, 8, 9, 10, 11), (0,) * 12),
    "D": Cube((0, 1, 2, 3, 5, 6, 7, 4), (0,) * 8, (0, 1, 2, 3, 5, 6, 7, 4, 8, 9, 10, 11), (0,) * 12),
    "R": Cube((4, 1, 2, 0, 7, 5, 6, 3), (2, 0, 0, 1, 1, 0, 0, 2), (8, 1, 2, 3, 11, 5, 6, 7, 4, 9, 10, 0), (0,) * 12),
    "L": Cube((0, 2, 6, 3, 4, 1, 5, 7), (0, 1, 2, 0, 0, 2, 1, 0), (0, 1, 10, 3, 4, 5, 9, 7, 8, 2, 6, 11), (0,) * 12),
    "F": Cube((1, 5, 2, 3, 0, 4, 6, 7), (1, 2, 0, 0, 2, 1, 0, 0), (0, 9, 2, 3, 4, 8, 6, 7, 1, 5, 10, 11), (0, 1, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0)),
    "B": Cube((0, 1, 3, 7, 4, 5, 2, 6), (0, 0, 1, 2, 0, 0, 2, 1), (0, 1, 2, 11, 4, 5, 6, 10, 8, 9, 3, 7), (0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 1)),
}

_FACE_V: dict[str, tuple[int, int, int]] = {
    "R": (1, 0, 0),
    "L": (-1, 0, 0),
    "U": (0, 1, 0),
    "D": (0, -1, 0),
    "F": (0, 0, 1),
    "B": (0, 0, -1),
}
_INV_V: dict[tuple[int, int, int], str] = {v: k for k, v in _FACE_V.items()}

CORNERS: tuple[tuple[str, str, str], ...] = (
    ("U", "R", "F"),
    ("U", "F", "L"),
    ("U", "L", "B"),
    ("U", "B", "R"),
    ("D", "F", "R"),
    ("D", "L", "F"),
    ("D", "B", "L"),
    ("D", "R", "B"),
)
EDGES: tuple[tuple[str, str], ...] = (
    ("U", "R"),
    ("U", "F"),
    ("U", "L"),
    ("U", "B"),
    ("D", "R"),
    ("D", "F"),
    ("D", "L"),
    ("D", "B"),
    ("F", "R"),
    ("F", "L"),
    ("B", "L"),
    ("B", "R"),
)


def _derive_rot(fn) -> Cube:
    cp, co, ep, eo = [0] * 8, [0] * 8, [0] * 12, [0] * 12
    for src, faces in enumerate(CORNERS):
        img = tuple(_INV_V[fn(*_FACE_V[f])] for f in faces)
        for dst, dfaces in enumerate(CORNERS):
            if set(img) == set(dfaces):
                cp[dst] = src
                co[dst] = dfaces.index(img[0])
                break
    for src, faces in enumerate(EDGES):
        img = tuple(_INV_V[fn(*_FACE_V[f])] for f in faces)
        for dst, dfaces in enumerate(EDGES):
            if set(img) == set(dfaces):
                ep[dst] = src
                eo[dst] = dfaces.index(img[0])
                break
    return Cube(tuple(cp), tuple(co), tuple(ep), tuple(eo))


# Whole-cube rotations derived directly from 3D geometry (x=R, y=U, z=F).
ROT_X: Cube = _derive_rot(lambda x, y, z: (x, z, -y))
ROT_Y: Cube = _derive_rot(lambda x, y, z: (-z, y, x))
ROT_Z: Cube = _derive_rot(lambda x, y, z: (y, -x, z))
ROT_X_INV: Cube = ROT_X.inverse()
ROT_Y_INV: Cube = ROT_Y.inverse()
ROT_Z_INV: Cube = ROT_Z.inverse()


def apply_alg(alg: str) -> Cube:
    """Apply a speedcubing algorithm to a solved cube and normalize final rotation."""
    moves = parse_algorithm(alg, include_auf_hint=True)
    c = Cube()
    rot = Cube()
    for base, power in moves:
        b = base[0].lower() if (len(base) == 2 and base[1] == "w") else base
        for _ in range(power):
            if b in BASE_MOVES:
                c = c.compose(BASE_MOVES[b])
            elif b == "r":
                c = c.compose(BASE_MOVES["L"]).compose(ROT_X)
                rot = rot.compose(ROT_X)
            elif b == "l":
                c = c.compose(BASE_MOVES["R"]).compose(ROT_X_INV)
                rot = rot.compose(ROT_X_INV)
            elif b == "u":
                c = c.compose(BASE_MOVES["D"]).compose(ROT_Y)
                rot = rot.compose(ROT_Y)
            elif b == "d":
                c = c.compose(BASE_MOVES["U"]).compose(ROT_Y_INV)
                rot = rot.compose(ROT_Y_INV)
            elif b == "f":
                c = c.compose(BASE_MOVES["B"]).compose(ROT_Z)
                rot = rot.compose(ROT_Z)
            elif b == "b":
                c = c.compose(BASE_MOVES["F"]).compose(ROT_Z_INV)
                rot = rot.compose(ROT_Z_INV)
            elif b == "M":
                c = (
                    c.compose(BASE_MOVES["R"])
                    .compose(BASE_MOVES["L"])
                    .compose(BASE_MOVES["L"])
                    .compose(BASE_MOVES["L"])
                    .compose(ROT_X_INV)
                )
                rot = rot.compose(ROT_X_INV)
            elif b == "E":
                c = (
                    c.compose(BASE_MOVES["U"])
                    .compose(BASE_MOVES["D"])
                    .compose(BASE_MOVES["D"])
                    .compose(BASE_MOVES["D"])
                    .compose(ROT_Y_INV)
                )
                rot = rot.compose(ROT_Y_INV)
            elif b == "S":
                c = (
                    c.compose(BASE_MOVES["F"])
                    .compose(BASE_MOVES["F"])
                    .compose(BASE_MOVES["F"])
                    .compose(BASE_MOVES["B"])
                    .compose(ROT_Z)
                )
                rot = rot.compose(ROT_Z)
            elif b == "x":
                c = c.compose(ROT_X)
                rot = rot.compose(ROT_X)
            elif b == "y":
                c = c.compose(ROT_Y)
                rot = rot.compose(ROT_Y)
            elif b == "z":
                c = c.compose(ROT_Z)
                rot = rot.compose(ROT_Z)
            else:
                raise ValueError(f"Unsupported move base: {base!r}")
    return c.compose(rot.inverse())


def setup_state(alg: str) -> Cube:
    """Return the pre-solution cube state solved by ``alg``."""
    return apply_alg(alg).inverse()


def extract_stickers(cube: Cube, mode: str) -> dict[str, list[str]]:
    """Extract diagram sticker labels for ZBLL (top-down LL) or ZBLS (isometric + EO mask)."""
    kind = mode.strip().upper()

    def c_face(slot: int, j: int) -> str:
        return CORNERS[cube.cp[slot]][(j - cube.co[slot]) % 3]

    def e_face(slot: int, j: int) -> str:
        return EDGES[cube.ep[slot]][(j - cube.eo[slot]) % 2]

    if kind == "ZBLL":
        return {
            "u": [
                c_face(2, 0), e_face(3, 0), c_face(3, 0),
                e_face(2, 0), "U", e_face(0, 0),
                c_face(1, 0), e_face(1, 0), c_face(0, 0),
            ],
            "top": [c_face(2, 2), e_face(3, 1), c_face(3, 1)],
            "bottom": [c_face(1, 1), e_face(1, 1), c_face(0, 2)],
            "left": [c_face(2, 1), e_face(2, 1), c_face(1, 2)],
            "right": [c_face(3, 2), e_face(0, 1), c_face(0, 1)],
        }

    if kind == "ZBLS":
        def zc(slot: int, j: int) -> str:
            piece = cube.cp[slot]
            if piece in (0, 1, 2, 3):
                return "X"
            return CORNERS[piece][(j - cube.co[slot]) % 3]

        def ze(slot: int, j: int) -> str:
            piece = cube.ep[slot]
            sidx = (j - cube.eo[slot]) % 2
            if piece in (0, 1, 2, 3):
                return "U" if sidx == 0 else "X"
            return EDGES[piece][sidx]

        return {
            "u": [
                zc(2, 0), ze(3, 0), zc(3, 0),
                ze(2, 0), "U", ze(0, 0),
                zc(1, 0), ze(1, 0), zc(0, 0),
            ],
            "f": [
                zc(1, 1), ze(1, 1), zc(0, 2),
                ze(9, 0), "F", ze(8, 0),
                zc(5, 2), ze(5, 1), zc(4, 1),
            ],
            "r": [
                zc(0, 1), ze(0, 1), zc(3, 2),
                ze(8, 1), "R", ze(11, 1),
                zc(4, 2), ze(4, 1), zc(7, 1),
            ],
            "back_l": [zc(2, 1), ze(2, 1), zc(1, 2)],
            "back_b": [zc(2, 2), ze(3, 1), zc(3, 1)],
        }

    raise ValueError(f"Unsupported diagram mode: {mode!r}")
