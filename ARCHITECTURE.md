# Architecture

`provenance-tags` is a two-module, zero-dependency value-object library. No I/O, no global state, no framework coupling.

## Module map

| Module | Responsibility |
|--------|----------------|
| `provenance_tags/tags.py` | The `ArtifactTags` value object, `make_tags()` constructor, `validate_tags()` (vocabulary-injectable validator), and the three generic default vocabularies (`DEFAULT_SCOPES`, `DEFAULT_SIGNAL_TYPES`, `DEFAULT_UNCERTAINTY`). |
| `provenance_tags/quality.py` | `verbatim_response_quality_check()` — a standalone substance predicate for free-text sign-off fields. Deliberately split out so consumers can depend on just this leaf. |
| `provenance_tags/__init__.py` | Re-exports the public API and `__version__`. |

## Data flow

```
producer ──► make_tags(...) ──► ArtifactTags ──► .to_dict() ──► persisted alongside the artifact
                                      │
                                      └► .render_footer() ──► human-readable one-liner

stored tag dict ──► validate_tags(dict, valid_*=YOUR_VOCAB) ──► (ok, errors)   # CI or runtime gate
```

## Seams (injection points)

| Seam | How to use it |
|------|----------------|
| **Vocabularies** | The whole point. Pass `valid_scopes` / `valid_signal_types` / `valid_uncertainty` to `validate_tags()` to enforce your domain's allow-lists. The `DEFAULT_*` frozensets are generic starters, not a fixed contract. |
| **Substance floor** | `verbatim_response_quality_check(text, min_chars=...)` — override `min_chars` per call site. |
| Runtime dependencies | **None.** Pure standard library. |
| Persistence | Caller-owned — the library only produces dicts and footers. |

## Design invariants

- **Schema is fixed; vocabulary is open.** The four keys never change; the allowed values are yours.
- **Stable for the long haul** — values are meant to survive in audit logs for years, so the schema resists churn.
- **Domain-neutral** — no default value names any industry or product.
