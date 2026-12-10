# 16 — GitHub Pages Research Portal Integration Blueprint

**Target Portal:** `https://bsdkijc-dev.github.io/bsdkijc-dev/` (verified live, last updated 2026-12-01)  
**Status:** `READY_FOR_REVIEW`

---

## 1. Portal Integration Architecture (6-Layer Evidence Stack)

1. **Layer 1 — Identity:** [ORCID: 0000-0003-0037-497X](https://orcid.org/0000-0003-0037-497X) & BSDK Mahkamah Agung RI researcher bio.
2. **Layer 2 — Research Discovery:** New **Collection 05: PFII Court Readiness & International Commercial Justice** on `bsdkijc-dev.github.io/bsdkijc-dev/`, indexed in `catalogue.json` and `llms.txt`.
3. **Layer 3 — Technical Implementation:** Links to the 6 `pfii-*` GitHub repositories (`14_GITHUB_REPOSITORY_BLUEPRINT.md`).
4. **Layer 4 — Data Products:** Links to Kaggle dataset DOIs (`15_KAGGLE_DATASET_BLUEPRINT.md`).
5. **Layer 5 — Analytical Reproducibility:** Embedded links to Kaggle Python/Pandas verification notebooks.
6. **Layer 6 — Institutional Policy Outputs:** Downloadable executive briefs, BPMN process maps, and readiness maturity scorecards.

---

## 2. Schema.org & `catalogue.json` Metadata Entry (`READY_FOR_REVIEW`)

```json
{
  "collection_id": "COLLECTION-05",
  "title": "PFII Court Readiness Micro-Architecture (UU No. 6 Tahun 2026)",
  "status": "PROPOSED_POLICY",
  "author_orcid": "https://orcid.org/0000-0003-0037-497X",
  "verification_method": "Verification-first (LAW_IN_FORCE / DRAFT_REGULATION / PROPOSED_POLICY)",
  "license_data": "CC BY 4.0",
  "license_code": "MIT",
  "disclaimer": "Independent academic and judicial policy research; not an official Mahkamah Agung RI issuance."
}
```
