# 17 — Evidence, Citation & Verification Audit

**Audit Date:** 10 December 2026  
**Auditor:** Agent 00 (Orchestrator) & Agent 01 (Legal Source Intelligence)

---

## 1. Verification Status Summary

| Status Category | Count | Key Verified Items |
| :--- | :---: | :--- |
| `LAW_IN_FORCE` | 9 | `UU 6/2026` (full text + Penjelasan), `UU 4/2026 (P2SK)`, `UU 48/2009`, `UU 3/2009`, `UU 30/1999`, `UU 27/2022 (PDP)`, `UUD 1945`, ORCID Identity, MKRI `430/PUU-XXIV/2026` |
| `REGULATION_ISSUED` | 2 | `PERMA 7/2022 jo. PERMA 1/2019` (e-Court / e-Litigasi), MA BUA `internal workshop invitation (not public) |
| `DRAFT_REGULATION` | 3 | Kemenkeu 4 draft rules (`RPerpres Kelembagaan`, `RPP Penetapan PFII`, `2 RPMK`) reported 13 Nov 2026 |
| `PROPOSED_POLICY` | 3 | Proposed `Peraturan Pengadilan PFII` (`Pasal 41(10)`, `Pasal 44(7)`), IJC Research Portal & `catalogue.json`, GitHub REST API (`31` repos verified; `0/6` `pfii-*` repos exist) |
| `INTERNATIONAL_BENCHMARK` | 2 | SICC Procedural Guide (2021/2022), DIFC/ADGM/QICDRC/AIFC comparative & SIFoCC enforcement memo |
| `ACCESS_UNVERIFIED` (Direct) | 2 | Direct scrape of private `kaggle.com/work/datasets` workspace (cross-verified via `catalogue.json` & ORCID) and `law.ui.ac.id` article |

---

## 2. Resolved Verification Notes & Explicit Gaps

1. **Promulgation Date Discrepancy (`UU 6/2026`) — RESOLVED:** Secondary tax/news portals ([DDTC](https://news.ddtc.co.id/literasi/kamus/1823787/apa-itu-pusat-finansial-internasional-indonesia-pfii), [MUC](https://muc.co.id/id/article/pemerintah-merilis-uu-no-6-tahun-2026-tentang-pfii-berikut-cakupannya), [Pajakku](https://pajakku.com/artikel/rincian-daftar-fasilitas-pajak-di-pfii-dalam-uu-62026)) cite `16 Agustus 2026`. However, three primary/authoritative sources independently confirm **19 August 2026** (`LN 2026 No. 111`, `TLN 7195`): (a) the official statutory text on [Ortax Data Center](https://datacenter.ortax.org/ortax/aturan/show/27312), (b) the official PDF hosted by [PB Taxand](https://www.pbtaxand.com/assets/uploads/files/1794219677-UU62026.pdf), and (c) the Constitutional Court petition summary for [Perkara Nomor 430/PUU-XXIV/2026](https://mkri.id/berita/pembentukan-uu-pfii-dipersoalkan-26232) (25 November 2026). **Resolution:** The `Pasal 72` 6-month deadline is anchored to **19 February 2027**, and `430/PUU-XXIV/2026` is logged in `02_LEGAL_SOURCE_REGISTER.csv` as an active constitutional litigation risk.
2. **Workshop role categories (`05_RACI_WORKSTREAM_MATRIX_ROLE_CATEGORIES.csv`) — RESOLVED FOR PUBLIC RELEASE:** The indicative workstream mapping is based on an MA RI internal preparation workshop for the PFII Court (December 2026). The source document is internal; its number, link and all participant names and posts are omitted. The public matrix shows generic role categories only.
3. **GitHub & Kaggle Portfolio Verification — PARTIALLY RESOLVED:**
   - **GitHub (`bsdkijc-dev`):** Verified live via [`api.github.com/users/bsdkijc-dev/repos`](https://api.github.com/users/bsdkijc-dev/repos?per_page=100) (**31 public repositories live**, confirming **0 of the 6 `pfii-*` repositories exist yet**) and [`catalogue.json`](https://bsdkijc-dev.github.io/bsdkijc-dev/catalogue.json) (45 datasets, 38 notebooks, 25/31 indexed repos).
   - **Kaggle (`kaggle.com/work/datasets`):** Direct access remains `ACCESS_UNVERIFIED` because `/work/datasets` is a login-gated creator workspace; dataset entries are cross-verified via `catalogue.json` and [ORCID](https://orcid.org/0000-0003-0037-497X).
