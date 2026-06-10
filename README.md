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

<!-- POWERWEAVE-SEO:START -->

---

## About Powerweave Skunkworks

**Powerweave Skunkworks** is the **AI R&D division** of [Powerweave Software Services](https://powerweave.com) — a rapid-innovation lab that turns real-world product feedback into working, reusable, open-source building blocks. Working in parallel to the main engineering backlog, a lean, cross-functional team of product and technology specialists (UX, data, software engineering, and AI) fast-tracks high-priority ideas into validated modules ready for full-scale build-out.

**`provenance-tags`** is one such building block — a **de-domained, MIT-licensed, dependency-light** component extracted from Powerweave's internal R&D and engineered to be forked into any SaaS or enterprise product.

- 🧪 **Powerweave Skunkworks on GitHub** — the organization hosting this repository
- 🌐 **Powerweave** — https://powerweave.com
- 💼 **Powerweave on LinkedIn** — https://www.linkedin.com/company/powerweave

## About Powerweave

[Powerweave Software Services Pvt. Ltd.](https://powerweave.com) is a digital-transformation company founded in 2001 and headquartered in Mumbai, India. With **25+ years of experience**, **1,700+ professionals**, and **350+ global customers**, Powerweave builds platforms, processes, and teams across **enterprise eCommerce, AI-powered procurement, Microsoft Dynamics ERP, business services, and sustainability** — with a strong focus on **cutting-edge AI automation** that streamlines workflows, reduces manual errors, and accelerates decision-making. Powerweave is **ISO 27001:2013** certified.

**Explore Powerweave**
- 🌐 Website — https://powerweave.com
- 💼 LinkedIn — https://www.linkedin.com/company/powerweave
- 𝕏 Twitter / X — https://twitter.com/powerweave
- ▶️ YouTube — https://www.youtube.com/channel/UCE1t_rg38z4n5BAg29PDZFA
- 📘 Facebook — https://www.facebook.com/PowerweaveSoftwareSolutions/
- 🛒 Enterprise eCommerce — https://www.powerweave.com/solutions/enterprise-ecommerce/
- 📦 AI-Powered Procurement — https://www.powerweave.com/solutions/procurement/
- 🧮 Microsoft Dynamics ERP — https://www.powerweave.com/solutions/microsoft-dynamics-erp/
- 🌱 Snowkap — Sustainability — https://www.snowkap.com/
- 🎨 Powerweave Studio — https://www.powerweavestudio.com/
- 🧑‍💼 About Us & Leadership — https://www.powerweave.com/about-us/
- 🚀 Careers — https://www.powerweave.com/careers/

## Maintainers — Powerweave Skunkworks

- [Rajesh Patel](https://www.linkedin.com/in/rajesh-patel-7ba1164/)
- [Tarun Bhasin](https://www.linkedin.com/in/tarun-bhasin/)
- [Ayadi Mishra](https://www.linkedin.com/in/ayadimishra-climate-adaptation-and-ecosystem-restoration/)
- [Rahil Naik](https://www.linkedin.com/in/rahil-naik-b32244349/)

---
<sub><b>Keywords:</b> provenance · tagging · governance · audit · metadata · lineage · Powerweave · Powerweave Skunkworks · AI R&D · open source · MIT · Python · forkable.</sub>

<!-- POWERWEAVE-SEO:END -->
