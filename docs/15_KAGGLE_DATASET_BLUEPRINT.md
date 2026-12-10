# 15 — Kaggle Dataset & Reproducible Notebook Blueprint

**Status:** `READY_FOR_REVIEW` (`https://www.kaggle.com/work/datasets` direct browse returned `ACCESS_UNVERIFIED`; Kaggle publication via `kaggle.com/judicialcollege` aligned with existing DOI pattern `10.34740/KAGGLE/DS/...`).

---

## 1. Proposed Dataset Bundles (Public, Non-Confidential Only)

| Dataset Slug | Core Files | Provenance & Privacy Guardrail | Companion Notebook |
| :--- | :--- | :--- | :--- |
| `pfii-court-legal-mandate-register` | `02_LEGAL_SOURCE_REGISTER.csv`, `uu_6_2026_article_map.csv` | Public legislation & official JDIH/Ortax URLs only; zero PII | `01_legal_dependency_eda.ipynb` |
| `pfii-international-commercial-court-benchmarks` | `sicc_difc_adgm_qicdrc_aifc_comparison.csv` | Official court guides & SIFoCC/academic sources; zero case secrets | `02_benchmark_transferability.ipynb` |
| `pfii-court-readiness-maturity-baseline` | `03_INSTITUTIONAL_CAPABILITY_MAP.csv`, `11_READINESS_MATURITY_MATRIX.csv` | Evidence-gated maturity scores (`Level 0–5`); no internal deliberations | `03_readiness_gap_audit.ipynb` |
| `pfii-legal-ai-citation-benchmark` | `synthetic_pfii_queries.jsonl`, `verified_provision_targets.csv` | Synthetic bilingual (EN/ID) benchmark; zero confidential court filings | `04_rag_citation_eval.ipynb` |

---

## 2. Mandatory Data Hygiene & Release Protocol

1. **Provenance:** Every row preserves `source_id`, `source_url`, `access_date`, `verification_status`, and `license` (`CC BY 4.0`).
2. **Confidentiality & Anonymization:** Strictly exclude internal Supreme Court drafts, personnel PII, and sealed case records.
3. **Validation Gate:** Run `pandas` schema, null-check, duplicate-ID, and URL-format validation before `kaggle datasets version -m "..."`.
4. **Storage Boundary:** Large binary corpora or embeddings (>100 MB) are excluded from GitHub and stored in versioned Kaggle/object storage with checksums.
