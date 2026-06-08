# Forking this into your product

There is no domain code to strip — the schema is already neutral. The work is supplying *your* vocabularies.

## 1. Define your vocabularies once

```python
# your_app/provenance.py
from provenance_tags import validate_tags as _validate

MY_SCOPES = {"universal", "tenant_specific", "region_specific"}
MY_SIGNAL_TYPES = {"customer", "fraud", "kyc", "ops", "n/a"}
MY_UNCERTAINTY = {"high", "medium", "low", "n/a"}

def validate(tags: dict):
    return _validate(
        tags,
        valid_scopes=MY_SCOPES,
        valid_signal_types=MY_SIGNAL_TYPES,
        valid_uncertainty=MY_UNCERTAINTY,
    )
```

Now every call site uses `your_app.provenance.validate`, and there is exactly one place that owns the allowed values.

## 2. Tag at the point of production

```python
from provenance_tags import make_tags

artifact["tags"] = make_tags(
    scope="tenant_specific",
    signal_type="fraud",
    attribution="rules-engine-v7",
    uncertainty="medium",
).to_dict()
```

## 3. Gate it

- **In CI** — iterate your stored artifacts and assert `validate(tags)[0]` for each; fail the build on the first violation.
- **At runtime** — call `validate()` before persisting; reject or quarantine on failure.

## 4. Extend the schema (rarely)

The four dimensions are meant to be permanent. If you genuinely need a fifth, prefer composing a wrapper dataclass that holds an `ArtifactTags` plus your extra field, rather than editing `ArtifactTags` — this keeps you on the upstream type and keeps the core four queryable everywhere.

## What NOT to change

- The four key names (`scope`, `signal_type`, `attribution`, `uncertainty`) — they are the cross-platform query contract.
- The "values live forever" discipline — prefer adding a new value over repurposing an old one, so historical audit rows stay meaningful.
