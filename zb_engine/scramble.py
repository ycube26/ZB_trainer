"""Speedcubing algorithm parser, inverter, and setup-scramble generator."""

from __future__ import annotations

import random
import re
from typing import Sequence

AUF_OPTIONS: tuple[str, ...] = ("", "U", "U'", "U2")

_REPEAT_RE = re.compile(r"\(([^()]+)\)\s*[xX](\d+)")
_PAREN_GROUP_RE = re.compile(r"\(([^()]*)\)")
_LEADING_BRACKET_RE = re.compile(r"^\s*\[[^\]]*\]\s*")
_TOKEN_RE = re.compile(r"^([UDRLFBudrlfbMESxyz]w?)(2'|2|3'|3|'|)$")

_SUFFIX_TO_POWER: dict[str, int] = {
    "": 1,
    "'": 3,
    "2": 2,
    "2'": 2,
    "3": 3,
    "3'": 1,
}


class AlgParseError(ValueError):
    """Raised when an algorithm string contains unrecognized move tokens."""


def _clean_unicode(alg: str) -> str:
    return (
        alg.replace("\u2019", "'")
        .replace("\u2018", "'")
        .replace("\xa0", " ")
        .replace("\u200c", "")
    )


def _format_move(base: str, power: int) -> str:
    if power == 1:
        return base
    if power == 2:
        return f"{base}2"
    return f"{base}'"


def _try_parse_token(token: str) -> tuple[str, int] | None:
    match = _TOKEN_RE.match(token)
    if not match:
        return None
    base, suffix = match.group(1), match.group(2)
    return base, _SUFFIX_TO_POWER[suffix]


def _drop_prose_parens(text: str) -> str:
    def _replace(match: re.Match[str]) -> str:
        inner = match.group(1).strip()
        if not inner:
            return " "
        tokens = inner.split()
        if all(_try_parse_token(tok) is not None for tok in tokens):
            return f" {inner} "
        return " "

    return _PAREN_GROUP_RE.sub(_replace, text)


def _expand_repeats(text: str) -> str:
    current = text
    for _ in range(10):
        expanded = _REPEAT_RE.sub(
            lambda m: " " + " ".join([m.group(1).strip()] * int(m.group(2))) + " ",
            current,
        )
        if expanded == current:
            break
        current = expanded
    return current


def parse_algorithm(alg: str, include_auf_hint: bool = True) -> list[tuple[str, int]]:
    """Parse a speedcubing algorithm into ``(base, power)`` tuples (power in 1..3)."""
    text = _clean_unicode(alg).strip()
    if not text:
        return []

    # Drop trailing alternative options after '/' (e.g., "... f' / B'").
    if "/" in text:
        text = text.split("/", 1)[0].strip()

    # Handle leading AUF hint brackets such as [U], [U'], [U2].
    if include_auf_hint:
        text = text.replace("[", " ").replace("]", " ")
    else:
        text = _LEADING_BRACKET_RE.sub("", text)
        text = text.replace("[", " ").replace("]", " ")

    # Expand repeat groups like (R U' R' U)x2 before removing prose notes.
    text = _expand_repeats(text)
    text = _drop_prose_parens(text)

    # Remove remaining grouping parentheses (including unclosed ones in source sheets).
    text = text.replace("(", " ").replace(")", " ")

    moves: list[tuple[str, int]] = []
    for tok in text.split():
        parsed = _try_parse_token(tok)
        if parsed is None:
            raise AlgParseError(f"Unrecognized move token {tok!r} in algorithm {alg!r}.")
        moves.append(parsed)
    return moves


def simplify_adjacent(moves: Sequence[tuple[str, int]]) -> list[tuple[str, int]]:
    """Merge/cancel consecutive moves sharing the same face/slice/rotation base."""
    stack: list[tuple[str, int]] = []
    for base, power in moves:
        p = power % 4
        if p == 0:
            continue
        if stack and stack[-1][0] == base:
            combined = (stack[-1][1] + p) % 4
            if combined == 0:
                stack.pop()
            else:
                stack[-1] = (base, combined)
        else:
            stack.append((base, p))
    return stack


def format_moves(moves: Sequence[tuple[str, int]]) -> str:
    return " ".join(_format_move(base, power) for base, power in moves)


def invert_moves(moves: Sequence[tuple[str, int]]) -> list[tuple[str, int]]:
    inverted = [(base, (4 - power) % 4) for base, power in reversed(moves)]
    return simplify_adjacent(inverted)


def invert_algorithm(alg: str, include_auf_hint: bool = True) -> str:
    """Return the inverted setup sequence for an algorithm string."""
    moves = parse_algorithm(alg, include_auf_hint=include_auf_hint)
    return format_moves(invert_moves(moves))


def generate_setup_scramble(
    alg: str,
    random_auf: bool = False,
    seed: int | None = None,
) -> dict:
    """Generate a setup scramble for a ZB case, optionally applying a random pre-AUF."""
    inv = invert_moves(parse_algorithm(alg, include_auf_hint=True))
    auf = ""
    if random_auf:
        rng = random.Random(seed)
        auf = rng.choice(AUF_OPTIONS)
        if auf:
            auf_moves = parse_algorithm(auf, include_auf_hint=True)
            inv = simplify_adjacent(inv + auf_moves)
    return {
        "setup": format_moves(inv),
        "auf": auf,
        "move_count": len(inv),
    }
