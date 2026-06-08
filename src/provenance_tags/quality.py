"""Substance check for free-text sign-off / rationale fields.

A common governance requirement is that a human-supplied justification (a
"verbatim response", a review note, an approval rationale) is *substantive* —
not an empty string, not ``"ok"``, not a wall of punctuation. This module
provides a single, dependency-free predicate for that check.

It is intentionally separate from :mod:`provenance_tags.tags` so that the
sign-off ledger (and any other consumer) can depend on just this leaf without
pulling in the tag schema.
"""
from __future__ import annotations

#: Default minimum number of non-whitespace characters for a response to count
#: as substantive. Override per call site if your domain needs a different floor.
DEFAULT_MIN_CHARS = 50


def verbatim_response_quality_check(text: str, *, min_chars: int = DEFAULT_MIN_CHARS) -> bool:
    """Return ``True`` iff ``text`` is a substantive free-text response.

    A response is substantive when it has at least ``min_chars`` non-whitespace
    characters AND contains at least one alphanumeric character (so a string of
    only punctuation/dashes is rejected). This never *weakens* a presence check —
    an empty or whitespace-only string always fails.
    """
    if not isinstance(text, str):
        return False
    non_ws = "".join(text.split())
    if len(non_ws) < min_chars:
        return False
    return any(ch.isalnum() for ch in non_ws)
