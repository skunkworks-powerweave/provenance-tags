# The moat: uniform provenance with one tiny dependency

## The problem

As a platform grows, every subsystem invents its own way of recording *where a thing came from* and *how much to trust it* — if it records anything at all. The result is an audit trail that can't be queried uniformly, confidence that's implicit and lost, and attribution that's guesswork. Retro-fitting consistency across dozens of subsystems is a migration nobody wants to run.

## The structural advantage

`provenance-tags` makes provenance a **single, four-key contract** that every artifact carries from birth: scope, signal_type, attribution, uncertainty. Because the schema is fixed and minimal, you can:

- **Query the whole platform uniformly** — "show every artifact attributed to X with uncertainty=high," across subsystems, because they all tag the same way.
- **Render a consistent footer everywhere** — chat, docs, logs, dashboards all show `[Scope: … | Signal: … | Attrib: … | Uncertainty: …]`.
- **Gate it in CI or at runtime** — `validate_tags()` rejects missing or out-of-vocabulary tags before they reach the audit log.

The decisive design choice is the **vocabulary/schema split**: the four dimensions are universal, but the allowed *values* are yours and are passed in at validation time. That is what lets the same primitive serve a fintech, a healthtech, and a logistics product without a fork.

## Why it is hard to retrofit

Provenance that wasn't captured can't be reconstructed. Adopting a uniform tag schema on day one costs almost nothing (it's ~120 lines, zero deps); bolting it on at year three means touching every producer and back-filling lineage that was never recorded. The smallness is the point — "tag everything" has to be cheap enough that there's no excuse not to.

## Pairs well with

A sign-off ledger (so every governed mutation carries both its tags and a maker-checker trail) and a Toulmin-argument layer (so the *reasoning* travels next to the *provenance*). Together they form a governance kernel that makes auditability structural rather than aspirational.
