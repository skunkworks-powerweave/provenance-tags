"""provenance-tags — a tiny, stable four-dimension provenance tag schema.

Public API:

    from provenance_tags import (
        ArtifactTags, make_tags, validate_tags,
        DEFAULT_SCOPES, DEFAULT_SIGNAL_TYPES, DEFAULT_UNCERTAINTY,
        verbatim_response_quality_check,
    )

The tag *vocabularies* are caller-supplied so the schema stays domain-neutral —
ship the generic defaults or pass your own allow-lists to ``validate_tags``.
See ``docs/API.md`` and ``examples/minimal``.
"""
from __future__ import annotations

from .quality import DEFAULT_MIN_CHARS, verbatim_response_quality_check
from .tags import (
    DEFAULT_SCOPES,
    DEFAULT_SIGNAL_TYPES,
    DEFAULT_UNCERTAINTY,
    ArtifactTags,
    make_tags,
    validate_tags,
)

__all__ = [
    "ArtifactTags",
    "make_tags",
    "validate_tags",
    "DEFAULT_SCOPES",
    "DEFAULT_SIGNAL_TYPES",
    "DEFAULT_UNCERTAINTY",
    "verbatim_response_quality_check",
    "DEFAULT_MIN_CHARS",
]

__version__ = "1.0.0"
