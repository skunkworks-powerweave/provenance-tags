# API reference

```python
from provenance_tags import (
    ArtifactTags, make_tags, validate_tags,
    DEFAULT_SCOPES, DEFAULT_SIGNAL_TYPES, DEFAULT_UNCERTAINTY,
    verbatim_response_quality_check, DEFAULT_MIN_CHARS,
)
```

## `ArtifactTags`

Dataclass with four string fields and defaults: `scope="universal"`, `signal_type="n/a"`, `attribution="system"`, `uncertainty="n/a"`.

| Method | Returns | Description |
|--------|---------|-------------|
| `to_dict()` | `dict` | Four-key dict for JSON persistence. |
| `render_footer()` | `str` | One-line footer `[Scope: … \| Signal: … \| Attrib: … \| Uncertainty: …]`; omits `n/a` signal_type and uncertainty. Returns `""` if nothing to show. |

## `make_tags(scope=, signal_type=, attribution=, uncertainty=) -> ArtifactTags`

Convenience constructor with the same defaults as `ArtifactTags`.

## `validate_tags(tags, *, valid_scopes=, valid_signal_types=, valid_uncertainty=) -> (bool, list)`

Validate a tag **dict**. Returns `(ok, errors)`.

- `tags`: the dict to validate (typically `ArtifactTags.to_dict()`).
- `valid_scopes` / `valid_signal_types` / `valid_uncertainty`: iterables of allowed values. Default to the `DEFAULT_*` frozensets; **pass your own to enforce a domain vocabulary**.

Flags: missing required key; scope/signal_type/uncertainty not in allow-list; attribution not a non-empty string.

## Default vocabularies

| Constant | Members |
|----------|---------|
| `DEFAULT_SCOPES` | `universal`, `tenant_specific` |
| `DEFAULT_SIGNAL_TYPES` | `customer`, `competitive`, `internal`, `technical`, `regulatory`, `operational`, `n/a` |
| `DEFAULT_UNCERTAINTY` | `high`, `medium`, `low`, `n/a` |

These are generic starters — extend or replace them via the `validate_tags` arguments.

## `verbatim_response_quality_check(text, *, min_chars=DEFAULT_MIN_CHARS) -> bool`

Returns `True` iff `text` has at least `min_chars` (default `50`) non-whitespace characters **and** contains at least one alphanumeric character. Rejects empty/whitespace-only/punctuation-only strings. Useful as a substance floor for sign-off rationale fields.
