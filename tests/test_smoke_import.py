"""Smoke test: the package and every public symbol import cleanly."""


def test_package_imports():
    import provenance_tags  # noqa: F401

    assert provenance_tags.__version__


def test_public_symbols_present():
    import provenance_tags as pt

    for name in (
        "ArtifactTags",
        "make_tags",
        "validate_tags",
        "DEFAULT_SCOPES",
        "DEFAULT_SIGNAL_TYPES",
        "DEFAULT_UNCERTAINTY",
        "verbatim_response_quality_check",
    ):
        assert hasattr(pt, name), f"missing public symbol: {name}"
        assert name in pt.__all__, f"{name} not exported in __all__"
