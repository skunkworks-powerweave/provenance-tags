# provenance-tags

**A tiny, stable provenance tag schema for governed artifacts.**

Attach four provenance dimensions to anything your system produces — a recommendation, a log entry, a generated document, a config change — so the artifact carries its own lineage:

| Dimension | Question it answers |
|-----------|---------------------|
| **scope** | who does this apply to? (`universal`, `tenant_specific`, …) |
| **signal_type** | what kind of signal/category is it? |
| **attribution** | who or what produced it? |
| **uncertainty** | how confident is the producer? (`high` / `medium` / `low`) |

## The moat

The schema is deliberately **small and stable** — every value you persist lives forever in your audit trail and must stay readable years later — while the *vocabularies* are **caller-supplied**, so the same schema works for any domain. Pair it with a per-artifact footer (`[Scope: … | Signal: … | Attrib: … | Uncertainty: …]`) and a CI/runtime validator and you get uniform, queryable provenance across an entire platform with one ~120-line dependency. See [docs/MOAT.md](docs/MOAT.md).

## Install

```bash
pip install -e .
```

Zero runtime dependencies — pure standard library, Python 3.9+.

## Quickstart

```python
from provenance_tags import make_tags, validate_tags

tags = make_tags(scope="tenant_specific", signal_type="customer",
                 attribution="intake-pipeline", uncertainty="high")

tags.render_footer()
# '[Scope: tenant_specific | Signal: customer | Attrib: intake-pipeline | Uncertainty: high]'

ok, errors = validate_tags(tags.to_dict())          # against generic defaults
ok, errors = validate_tags(tags.to_dict(),           # against YOUR vocabulary
                           valid_signal_types={"customer", "fraud", "kyc"})
```

Bonus: `verbatim_response_quality_check(text)` — a dependency-free substance check for free-text sign-off/rationale fields (≥50 non-whitespace chars, not punctuation-only).

## What's here

- `ArtifactTags`, `make_tags` — the four-dimension tag value object + footer renderer
- `validate_tags(...)` — validate a tag dict against caller-supplied vocabularies
- `DEFAULT_SCOPES`, `DEFAULT_SIGNAL_TYPES`, `DEFAULT_UNCERTAINTY` — generic starter vocabularies
- `verbatim_response_quality_check(...)` — substance predicate for sign-off text

Full reference: [docs/API.md](docs/API.md). Adapting vocabularies for your domain: [docs/FORKING.md](docs/FORKING.md).

## License

MIT — see [LICENSE](LICENSE).
