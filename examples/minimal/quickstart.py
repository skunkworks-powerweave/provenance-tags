"""Minimal, runnable example — no domain dependencies.

    python examples/minimal/quickstart.py
"""
from provenance_tags import make_tags, validate_tags, verbatim_response_quality_check

# 1) Tag an artifact at the point of production.
tags = make_tags(
    scope="tenant_specific",
    signal_type="operational",
    attribution="ingest-pipeline",
    uncertainty="medium",
)
print("footer:", tags.render_footer())
print("dict:  ", tags.to_dict())

# 2) Validate against the generic defaults.
ok, errors = validate_tags(tags.to_dict())
print("valid against defaults:", ok, errors)

# 3) Validate against your own domain vocabulary.
ok, errors = validate_tags(
    make_tags(signal_type="kyc").to_dict(),
    valid_signal_types={"kyc", "fraud", "n/a"},
)
print("valid against custom vocab:", ok, errors)

# 4) Substance-check a free-text sign-off rationale.
print(
    "rationale substantive:",
    verbatim_response_quality_check(
        "Released after the second reviewer confirmed the figures against source."
    ),
)
