# 01 — Executive Readiness Brief: Pengadilan Pusat Finansial Internasional Indonesia (PFII Court)

**Prepared by:** PFII Court Readiness Micro-Architecture Orchestrator (Research & Design Mandate)  
**Researcher Context:** Cecep Mustafa, S.H., LL.M., Ph.D. — Hakim Yustisial, Badan Strategi Kebijakan dan Diklat Hukum dan Peradilan (BSDK), Mahkamah Agung Republik Indonesia ([ORCID: 0000-0003-0037-497X](https://orcid.org/0000-0003-0037-497X))  
**Assessment Date:** 10 December 2026  
**Mandate Boundary:** This is an independent, evidence-based research and architecture blueprint (`PROPOSED_POLICY`). It does **not** constitute an official Supreme Court issuance, personnel appointment, or approved organizational structure.

---

## 1. Executive Summary & Statutory Mandate

**Undang-Undang Nomor 6 Tahun 2026 tentang Pusat Finansial Internasional Indonesia (UU 6/2026)** ([LN 2026 No. 111, TLN 7195](https://datacenter.ortax.org/ortax/aturan/show/27312)), signed and promulgated on **19 August 2026** (confirmed 19 August 2026 across Ortax, [PB Taxand PDF](https://www.pbtaxand.com/assets/uploads/files/1794219677-UU62026.pdf), and [MKRI Perkara 430/PUU-XXIV/2026](https://mkri.id/berita/pembentukan-uu-pfii-dipersoalkan-26232)), establishes **Pengadilan PFII** as a specialized court (*pengadilan khusus*) within the general judicature (*lingkungan peradilan umum*) under **Mahkamah Agung Republik Indonesia (MA RI)** (`Pasal 38 ayat (1)–(2)`).

While the statute grants Pengadilan PFII unprecedented operational autonomy—covering case management, registry, budget, staffing, technology, and execution (`Pasal 38 ayat (3)`), English as the working language (`Pasal 66`), the ability to adopt international commercial and *common law* principles (`Pasal 67 ayat (3)–(4)`), and foreign *ad hoc* judges (`Pasal 41 ayat (7)–(9)`)—**statutory enactment alone does not create operational readiness**. Under `Pasal 72`, all implementing regulations must be issued within **6 months of promulgation (by 19 February 2027)**—leaving **71 calendar days** from 10 December 2026.

## 2. Core Readiness Findings (10 Executive Questions Answered)

1. **What does PFII Court need to become operationally ready?**
   - **Normative completion:** Issuance of the four Ministry of Finance/Executive draft regulations (`RPerpres Kelembagaan`, `RPP Tata Cara Penetapan PFII`, `RPMK Fasilitas Perpajakan`, `RPMK Pengalokasian Anggaran`) ([MUC, 16 Nov 2026](https://muc.co.id/id/article/kemenkeu-siapkan-4-aturan-pelaksana-pfii-termasuk-pmk-fasilitas-pajak)), followed by **Peraturan Pengadilan PFII** approved by the Chief Justice (`Pasal 41 ayat (10)`, `Pasal 44 ayat (7)`).
   - **Institutional separation & staffing:** Appointment of `Ketua` and `Wakil Ketua` (`Pasal 41 ayat (2)`), `Hakim Agung` and `Hakim Ad Hoc` (WNI/WNA) (`Pasal 42`), and an independent bilingual Registry (`Panitera`, `Sekretaris`, `Juru Sita`).
   - **Bilingual digital & knowledge infrastructure:** Zero-trust e-Filing/e-Litigasi, WORM digital evidence vault, and a provenance-verified Legal Knowledge Graph covering Indonesian lex specialis and international commercial principles.

2. **Which legal and institutional dependencies are critical?**
   - **Sequential dependency trap:** `Peraturan Pengadilan PFII` (procedure, formations, counsel admission) must be issued by `Ketua Pengadilan PFII` with `Ketua MA` approval (`Pasal 41(10)`, `Pasal 44(7)`), yet `Ketua Pengadilan PFII` cannot be appointed until `Dewan PFII` is constituted under the pending `RPerpres Kelembagaan` (`Pasal 34`, `Pasal 41(2)`).
   - **Arbitration & PN Jakarta Pusat boundary:** `Pasal 37` bars PFII Court jurisdiction where parties have a valid arbitration agreement, while `Penjelasan Pasal 39(2)(a)` bars re-filing arbitral enforcement already submitted to PN Jakarta Pusat.
   - **Constitutional & finality tension:** `Pasal 39(12)` bars cassation (*kasasi*) and judicial review (*peninjauan kembali*) against PFII Appellate judgments, except narrow cassation on refusal of international arbitral award enforcement tied to national interest (`Pasal 39(3)`), requiring watertight procedural fairness at First Instance and Appeal ([Dandapala, 5 Nov 2026](https://dandapala.com/opini/detail/pengadilan-pfii-di-bawah-mahkamah-agung-peluang-dan-tantangan)).

3. **Which business processes need to be designed first?**
   - **Priority 1 (Day 1–30):** `PROC-01` Bilingual e-Filing & Intake, `PROC-02` Jurisdiction & Arbitration Screening (`Pasal 37` / `Pasal 39`), `PROC-04` Conflict-of-Interest Checking (critical for *ad hoc* WNA/WNI judges), and `PROC-08` Urgent Interim Relief (`Pasal 44(3)`, `Pasal 44(5)`).
   - **Priority 2 (Day 31–90):** `PROC-06` Case Management Conference, `PROC-09` Remote Hearing & Digital Evidence, `PROC-11` Judgment Drafting & Publication, and `PROC-13` National Execution & Foreign Judicial Assistance (`Pasal 44(2)`, `Pasal 44(4)`).

4. **Which digital capabilities are indispensable?**
   - Bilingual (EN/ID) Digital Case Management System (DCMS) with API interoperability to MA e-Court (`PERMA 7/2022` baseline) without hard-coupling legacy constraints.
   - Cryptographic (SHA-256) WORM Digital Evidence Vault & Remote Hearing Studio (`Pasal 44(5)–(6)`).
   - `UU 27/2022 (PDP)`-compliant Identity & Access Management (IAM), cross-border data transfer controls, and Human-in-the-Loop Legal Knowledge Graph / RAG (`Neo4j` + `Qdrant`).

5. **What are the most significant implementation risks?**
   - **Pending constitutional review:** Formal (pengujian formil) review at MKRI, preliminary hearing ([Perkara Nomor 430/PUU-XXIV/2026](https://mkri.id/berita/pembentukan-uu-pfii-dipersoalkan-26232), 25 November 2026) challenging the legislative formation of UU 6/2026.
   - **Regulatory deadline compression:** 71 days remaining until `Pasal 72` deadline (19 Feb 2027).
   - **Judicial capacity bottleneck:** Shortage of career/Supreme Court judges and registry clerks fluent in legal English and *common law* commercial principles (`Pasal 42`, `Pasal 66`, `Pasal 67(3)`).
   - **Ethics & conflict-of-interest exposure:** Foreign *ad hoc* judges (`Pasal 41(8)–(9)`) require binding ethics, recusal, and disclosure rules before hearing a single case.
   - **AI & confidentiality leakage:** Unauthorized use of commercial LLMs on sealed commercial/financial disputes violating `UU PDP` and `Pasal 44(5)` confidentiality orders.

6. **How should readiness be measured?**
   - An evidence-gated **6-level Readiness Maturity Model** (`Level 0 Unassessed` to `Level 5 Tested and Independently Validated`) across 10 core institutional capabilities (`11_READINESS_MATURITY_MATRIX.csv`), where **no capability can advance without verifiable documentary or test evidence**.

7. **Which existing open research assets can the readiness workstreams reuse?**
   - Based on verified public records ([ORCID](https://orcid.org/0000-0003-0037-497X); [IJC Portal](https://bsdkijc-dev.github.io/bsdkijc-dev/)), the most directly reusable open assets support: (a) **Legal Knowledge Graph & AI/RAG Assurance** (leveraging existing `IJC 4-Mode KMS`, `JPAIS`, `Neo4j/Qdrant` stack), (b) **Readiness M&E & Open Justice Observatory** (leveraging `Master Court Registry 2026`, `IOJO`, `Transparency Scorecard`), and (c) **Judicial Policy & BSDK Curriculum Design**.

8. **Which open research deliverables are proposed for 30, 60, and 90 days?**
   - **30 Days:** Verified UU 6/2026 Legal Source & Dependency Register; Draft PFII Legal Knowledge Graph Schema v1.0; Baseline Competency Assessment Instrument for BSDK.
   - **60 Days:** Bilingual Citation-Verification Benchmark for PFII AI/RAG; Draft Procedural Rules Gap-Analysis Brief; PFII Readiness Maturity Dashboard prototype.
   - **90 Days:** Reproducible Open-Source PFII Readiness Repository Suite on GitHub + synthetic/public Kaggle datasets + BSDK Executive Training Module on *Common Law* & Legal English Research.

9. **How can the contribution be evidenced through public, reproducible research?**
   - Through a 6-layer open-science architecture (ORCID → GitHub Pages Portal → 6 modular GitHub Repositories → Versioned Kaggle Datasets with DOIs → Reproducible Python/Pandas Notebooks → Policy Briefs), strictly excluding confidential court records and preserving institutional neutrality.

10. **Which decisions require formal leadership approval?**
    - **Presidential:** Issuance of `RPerpres Kelembagaan` and `RPP Penetapan PFII`; appointment of `Dewan PFII`, `Ketua/Wakil Ketua`, and `Hakim` Pengadilan PFII (`Pasal 15`, `Pasal 41`).
    - **Ketua Mahkamah Agung RI:** Vetting of `Ketua/Wakil Ketua` nominees (`Pasal 41(2)`), assignment of `Hakim Agung` (`Pasal 39(11)`, `Pasal 42(1)`), and formal approval of `Peraturan Pengadilan PFII` on formations (`Pasal 41(10)`) and procedural law (`Pasal 44(7)`).
    - **Ketua Pengadilan PFII:** Practice directions, counsel admission/discipline (`Pasal 43(1)`), division structure (`Pasal 43(4)`), and internal judicial/administrative governance.
