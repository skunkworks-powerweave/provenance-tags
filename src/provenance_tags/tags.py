"""A small, stable provenance tag schema for governed artifacts.

Every artifact a system produces — a recommendation, a log entry, a generated
document, a config change — can carry four provenance dimensions:

* ``scope``       — which audience the artifact applies to
* ``signal_type`` — what kind of signal/category it represents
* ``attribution`` — who (or what) produced it
* ``uncertainty`` — how confident the producer is

The schema is intentionally tiny and stable: every value you persist lives
forever in your audit trail and must stay readable years later. The
*vocabularies* (which scopes, which signal types) are deliberately
**caller-supplied** so the schema is domain-neutral — ship the generic defaults
below or pass your own allow-lists to :func:`validate_tags`.

Pure standard library; serializes cleanly to JSON.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Tuple


# ── Generic default vocabularies ─────────────────────────────────────────────
# Override any of these by passing your own allow-list to validate_tags().

#: Default audiences. ``universal`` = applies to everyone; ``tenant_specific`` =
#: scoped to one tenant/customer/account.
DEFAULT_SCOPES: frozenset = frozenset({"universal", "tenant_specific"})

#: Default signal categories — broad and domain-neutral. Real deployments
#: usually extend this with their own categories via the validate_tags() arg.
DEFAULT_SIGNAL_TYPES: frozenset = frozenset(
    {
        "customer",     # direct subject feedback / behavior
        "competitive",  # external / competitive intelligence
        "internal",     # internal strategy / vision
        "technical",    # tool / capability / system signal
        "regulatory",   # compliance / legal
        "operational",  # process / lifecycle event
        "n/a",          # no signal type applies
    }
)

#: Default confidence bands.
DEFAULT_UNCERTAINTY: frozenset = frozenset({"high", "medium", "low", "n/a"})


@dataclass
class ArtifactTags:
    """The universal four-dimension tag set applied to every governed artifact."""

    scope: str = "universal"
    signal_type: str = "n/a"
    attribution: str = "system"  # who/what produced it
    uncertainty: str = "n/a"

    def to_dict(self) -> dict:
        """Serialize to a plain four-key dict (suitable for JSON persistence)."""
        return {
            "scope": self.scope,
            "signal_type": self.signal_type,
            "attribution": self.attribution,
            "uncertainty": self.uncertainty,
        }

    def render_footer(self) -> str:
        """Render a single-line scannable footer for chat/doc display.

        Format: ``[Scope: X | Signal: Y | Attrib: Z | Uncertainty: W]``.
        ``n/a`` values for ``signal_type`` and ``uncertainty`` are omitted so the
        footer stays compact when only the structural fields apply.
        """
        parts: list[str] = []
        if self.scope and self.scope != "n/a":
            parts.append(f"Scope: {self.scope}")
        if self.signal_type and self.signal_type != "n/a":
            parts.append(f"Signal: {self.signal_type}")
        if self.attribution:
            parts.append(f"Attrib: {self.attribution}")
        if self.uncertainty and self.uncertainty != "n/a":
            parts.append(f"Uncertainty: {self.uncertainty}")
        return f"[{' | '.join(parts)}]" if parts else ""


def make_tags(
    scope: str = "universal",
    signal_type: str = "n/a",
    attribution: str = "system",
    uncertainty: str = "n/a",
) -> ArtifactTags:
    """Convenience constructor — keeps call sites readable when only a couple of
    fields are non-default."""
    return ArtifactTags(
        scope=scope,
        signal_type=signal_type,
        attribution=attribution,
        uncertainty=uncertainty,
    )


def validate_tags(
    tags: dict,
    *,
    valid_scopes: Iterable[str] = DEFAULT_SCOPES,
    valid_signal_types: Iterable[str] = DEFAULT_SIGNAL_TYPES,
    valid_uncertainty: Iterable[str] = DEFAULT_UNCERTAINTY,
) -> Tuple[bool, list]:
    """Validate a tag dict against the (caller-supplied) vocabularies.

    Returns ``(ok, errors)`` where ``errors`` is a list of human-readable
    messages — empty when ``ok=True``. Pass your own ``valid_*`` allow-lists to
    enforce a domain-specific vocabulary; omit them to use the generic defaults.

    Errors flagged:
      - Missing required key (any of scope, signal_type, attribution, uncertainty)
      - scope / signal_type / uncertainty not in the corresponding allow-list
      - attribution not a non-empty string
    """
    scopes = set(valid_scopes)
    signal_types = set(valid_signal_types)
    uncertainty = set(valid_uncertainty)

    errors: list = []

    for key in ("scope", "signal_type", "attribution", "uncertainty"):
        if key not in tags:
            errors.append(f"missing required key: {key}")

    if "scope" in tags and tags["scope"] not in scopes:
        errors.append(f"invalid scope: {tags['scope']!r}")
    if "signal_type" in tags and tags["signal_type"] not in signal_types:
        errors.append(f"invalid signal_type: {tags['signal_type']!r}")
    if "uncertainty" in tags and tags["uncertainty"] not in uncertainty:
        errors.append(f"invalid uncertainty: {tags['uncertainty']!r}")
    if "attribution" in tags and not (
        isinstance(tags["attribution"], str) and tags["attribution"].strip()
    ):
        errors.append("attribution must be a non-empty string")

    return (len(errors) == 0, errors)
