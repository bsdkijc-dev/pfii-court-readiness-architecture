# 14 — GitHub Repository Blueprint (`bsdkijc-dev`)

**Status:** `READY_FOR_REVIEW` (Verified via GitHub REST API [`api.github.com/users/bsdkijc-dev/repos`](https://api.github.com/users/bsdkijc-dev/repos?per_page=100) and [`catalogue.json`](https://bsdkijc-dev.github.io/bsdkijc-dev/catalogue.json) on 10 December 2026: **31 public repositories** currently exist under `bsdkijc-dev`, and **0 of the 6 proposed `pfii-*` repositories exist yet**).

---

## 1. Proposed 6-Repository Modular Architecture

| Repository Name | Exists Today? | Primary Purpose | Core Contents | License |
| :--- | :---: | :--- | :--- | :--- |
| `pfii-court-readiness-architecture` | No (0/1) | Master blueprint, legal dependency map, org options, enterprise architecture | `README.md`, `docs/01_executive_brief.md`, `data/legal_sources.csv`, `CITATION.cff` | CC BY 4.0 (docs/data) / MIT (code) |
| `pfii-court-business-process-models` | No (0/1) | 15-stage court lifecycle, BPMN 2.0 XML/Mermaid models, SLA/control specs | `bpmn/`, `mermaid/`, `process_catalog.csv`, validation scripts | MIT / CC BY 4.0 |
| `pfii-legal-knowledge-graph-schema` | No (0/1) | JSON Schema, Neo4j Cypher DDL, provenance & temporal validity rules | `schema/kg_schema.json`, `cypher/constraints.cypher`, `tests/validate_schema.py` | MIT |
| `pfii-international-court-benchmark` | No (0/1) | Structured comparison of SICC, DIFC, ADGM, QICDRC, AIFC & transferability | `data/court_benchmarks.csv`, `notebooks/comparative_eda.ipynb` | CC BY 4.0 |
| `pfii-judicial-readiness-indicators` | No (0/1) | 6-level maturity model, capability map, KPI definitions, PMO tracker | `data/maturity_matrix.csv`, `src/score_readiness.py` | MIT / CC BY 4.0 |
| `pfii-legal-ai-evaluation-framework` | No (0/1) | Citation-verification benchmark, `UU PDP` / confidentiality guardrails, RAG tests | `benchmarks/citation_eval.py`, `policy/ai_governance.md` | MIT |

---

## 2. Mandatory Repository Standards (Per Project Checklist)

Every repository must include:
1. `README.md` (Research question, Scope & limitations, Legal sources, Methodology, Data dictionary, Reproducibility instructions, Versioning, Citation metadata, Institutional neutrality disclaimer, Quality assurance, Roadmap)
2. `CITATION.cff` (linked to `ORCID: 0000-0003-0037-497X`)
3. `.github/workflows/validate.yml` (automated CSV/JSON schema & link-check CI)
4. `DISCLAIMER.md` (explicitly separating personal/academic research from official Mahkamah Agung RI policy)

---

## 3. Safe Pre-Creation & Branching Commands (`READY_FOR_REVIEW`)

```bash
# Step 1: Re-confirm existing repositories to prevent duplicates (31 repos verified live on 2026-12-10)
gh repo list bsdkijc-dev --limit 100 --json name

# Step 2: Create repository (only if absent) and initialize feature branch
gh repo create bsdkijc-dev/pfii-court-readiness-architecture --public --description "Evidence-based readiness architecture for PFII Court (UU 6/2026)"
git checkout -b feat/initial-readiness-blueprint

# Step 3: Validate schemas locally before commit
python3 -m pytest tests/
```
