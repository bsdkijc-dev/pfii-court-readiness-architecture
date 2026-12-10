# PFII Court Readiness Micro-Architecture (UU Nomor 6 Tahun 2026)

Evidence-based institutional, procedural, digital, knowledge-graph and AI-governance readiness architecture for **Pengadilan Pusat Finansial Internasional Indonesia (Pengadilan PFII)**, the specialised court created by **UU Nomor 6 Tahun 2026** (promulgated 19 August 2026; LN 2026 No. 111, TLN No. 7195).

**Author:** Cecep Mustafa ([ORCID 0000-0003-0037-497X](https://orcid.org/0000-0003-0037-497X))
**Dataset DOI:** [10.34740/kaggle/dsv/23883157](https://doi.org/10.34740/kaggle/dsv/23883157) · Kaggle: https://www.kaggle.com/datasets/judicialcollege/pfii-court-readiness-architecture-uu-62026

> **Status: `PROPOSED_POLICY` — independent research.** Nothing here is an official issuance, appointment, or approved structure of Mahkamah Agung RI or Dewan PFII. See [DISCLAIMER.md](DISCLAIMER.md).

## Research question
What does the PFII Court need, legally, institutionally and digitally, to become operationally ready before and after the 19 February 2027 deadline for implementing regulations (Pasal 72)?

## Contents
| Path | What it is |
| --- | --- |
| `docs/01_EXECUTIVE_READINESS_BRIEF.md` | Ten executive questions answered |
| `docs/04_PROPOSED_ORGANIZATION_OPTIONS.md` | Three operating models, decision rights and governance firewalls |
| `docs/06_END_TO_END_COURT_PROCESS.md` | 15-stage court lifecycle with controls, KPIs and exception paths |
| `docs/07_BPMN_PROCESS_MODELS.md` | BPMN 2.0-compatible Mermaid process models |
| `docs/08_ENTERPRISE_ARCHITECTURE.md` | Digital court enterprise architecture |
| `docs/10_AI_GOVERNANCE_AND_RISK_FRAMEWORK.md` | AI red lines, risk tiers and assurance metrics |
| `docs/12_IMPLEMENTATION_ROADMAP_30_60_90_180_DAYS.md` | Phased roadmap anchored on 10 Dec 2026 |
| `docs/14`–`16` | Repository, Kaggle and portal blueprints |
| `docs/17_EVIDENCE_AND_CITATION_AUDIT.md` | Source verification audit |
| `docs/18_FINAL_EXECUTIVE_PRESENTATION.md` | Slide-style summary |
| `data/02_LEGAL_SOURCE_REGISTER_PUBLIC.csv` | 19 sources with verification status and access date |
| `data/03_INSTITUTIONAL_CAPABILITY_MAP.csv` | 10 institutional capabilities |
| `data/05_RACI_WORKSTREAM_MATRIX_ROLE_CATEGORIES.csv` | Indicative 26-slot workstream mapping by **role category only** |
| `data/11_READINESS_MATURITY_MATRIX.csv` | 6-level evidence-gated maturity scores |
| `schema/09_DATA_AND_KNOWLEDGE_GRAPH_SCHEMA.json` | Legal knowledge graph JSON Schema |
| `tests/validate_bundle.py` | Validation run by CI |

## Method and limitations
- Legal sources are statutes and official or reputable secondary sources, each recorded with a verification status and access date (10 Dec 2026). Draft regulations are labelled `DRAFT_REGULATION`; proposals are labelled `PROPOSED_POLICY`.
- Maturity scores are the author's assessment from public evidence; they are not an official audit.
- **Privacy:** the workstream matrix shows generic role categories only. No participant names, posts, court names or internal documents are published.

## Reproduce
```bash
python3 tests/validate_bundle.py
```

## Licence
Documents and data: CC BY 4.0. Code (`tests/`, workflow): MIT.

## How to cite
Mustafa, C. (2026). *PFII Court Readiness Micro-Architecture (UU Nomor 6 Tahun 2026)* (Version 1.0.0) [Data set]. Kaggle. https://doi.org/10.34740/kaggle/dsv/23883157
