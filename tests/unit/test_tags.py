"""Unit tests for the provenance tag schema + quality check."""

from provenance_tags import (
    DEFAULT_SCOPES,
    DEFAULT_SIGNAL_TYPES,
    DEFAULT_UNCERTAINTY,
    ArtifactTags,
    make_tags,
    validate_tags,
    verbatim_response_quality_check,
)


def test_defaults_are_neutral():
    t = ArtifactTags()
    assert t.scope == "universal"
    assert t.signal_type == "n/a"
    assert t.attribution == "system"
    assert t.uncertainty == "n/a"


def test_to_dict_has_four_keys():
    d = make_tags().to_dict()
    assert set(d) == {"scope", "signal_type", "attribution", "uncertainty"}


def test_render_footer_omits_na_signal_and_uncertainty():
    t = make_tags(scope="tenant_specific", attribution="intake")
    footer = t.render_footer()
    assert "Scope: tenant_specific" in footer
    assert "Attrib: intake" in footer
    assert "Signal:" not in footer  # n/a omitted
    assert "Uncertainty:" not in footer  # n/a omitted


def test_render_footer_full():
    t = make_tags(scope="universal", signal_type="customer",
                  attribution="x", uncertainty="high")
    assert t.render_footer() == "[Scope: universal | Signal: customer | Attrib: x | Uncertainty: high]"


def test_validate_against_defaults_ok():
    ok, errors = validate_tags(make_tags(signal_type="customer").to_dict())
    assert ok, errors


def test_validate_flags_unknown_signal_type_against_defaults():
    ok, errors = validate_tags(make_tags(signal_type="kyc").to_dict())
    assert not ok
    assert any("signal_type" in e for e in errors)


def test_validate_accepts_custom_vocabulary():
    ok, errors = validate_tags(
        make_tags(signal_type="kyc").to_dict(),
        valid_signal_types={"kyc", "fraud", "n/a"},
    )
    assert ok, errors


def test_validate_flags_missing_keys():
    ok, errors = validate_tags({"scope": "universal"})
    assert not ok
    assert any("missing required key" in e for e in errors)


def test_validate_flags_empty_attribution():
    d = make_tags().to_dict()
    d["attribution"] = "   "
    ok, errors = validate_tags(d)
    assert not ok
    assert any("attribution" in e for e in errors)


def test_default_vocabularies_are_frozensets():
    assert isinstance(DEFAULT_SCOPES, frozenset)
    assert "n/a" in DEFAULT_SIGNAL_TYPES
    assert "high" in DEFAULT_UNCERTAINTY


def test_quality_check_rejects_short_and_punctuation():
    assert not verbatim_response_quality_check("ok")
    assert not verbatim_response_quality_check("." * 80)
    assert not verbatim_response_quality_check("   ")
    assert not verbatim_response_quality_check(None)  # type: ignore[arg-type]


def test_quality_check_accepts_substantive_text():
    text = ("Approved because the requesting team confirmed the budget line "
            "and the compliance review passed without exceptions.")
    assert verbatim_response_quality_check(text)


def test_quality_check_min_chars_override():
    assert verbatim_response_quality_check("short but ok here", min_chars=5)
