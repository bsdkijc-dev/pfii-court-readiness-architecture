# 12 — Implementation Roadmap (30 / 60 / 90 / 180 Days)

**Anchor Date:** 10 December 2026  
**Statutory Milestone (`Pasal 72` UU 6/2026):** **19 February 2027** (71 calendar days from 10 Dec 2026) — 6-month statutory deadline for implementing regulations.  
**Status:** `PROPOSED_POLICY` (Subject to formal approval by `Ketua Mahkamah Agung RI`, `Dewan PFII`, and `Presiden RI`).

---

## Phase 1: Days 1–30 (10 Dec 2026 – 9 Jan 2027) — Legal Alignment & Core Architecture Freeze

| Priority | Action Item | Owner (Proposed) | Dependency | Output / Gate |
| :--- | :--- | :--- | :--- | :--- |
| **P0** | Align MA RI input on pending `RPerpres Kelembagaan` & `RPP Penetapan PFII` (`Pasal 34`, `Pasal 3(7)`) | Biro Hukum MA & Kemenkeu | Kemenkeu inter-ministerial drafts | Formal MA comments submitted |
| **P0** | Establish Joint MA–PFII Readiness Taskforce & confirm 26-participant roster (`05_RACI`) | Pimpinan MA RI | Leadership decree | Taskforce charter & RACI locked |
| **P1** | Draft `Peraturan Pengadilan PFII` Skeleton (Formations `Pasal 41(10)`, Procedure `Pasal 44(1)`, Counsel `Pasal 43(1)`) | Pokja Hukum Acara MA | Comparative SICC/DIFC/PERMA 7/2022 | Zero-draft procedural code |
| **P1** | Baseline Judicial English & Common Law Competency Assessment (`Pasal 42`) | BSDK MA RI (IJC) | HR data from Badilum/MA | Competency gap baseline |
| **P1** | Publish PFII Legal Knowledge Graph Schema v1.0 & seed `UU 6/2026` corpus | BSDK / Knowledge Eng | `09_DATA_AND_KNOWLEDGE_GRAPH_SCHEMA.json` | Verified graph v1.0 |

---

## Phase 2: Days 31–60 (10 Jan 2027 – 8 Feb 2027) — Regulatory Completion & Digital/HR Build

| Priority | Action Item | Owner (Proposed) | Dependency | Output / Gate |
| :--- | :--- | :--- | :--- | :--- |
| **P0** | Finalize `Ketua` & `Wakil Ketua` vetting protocol (`Pasal 41(2)`) & `Hakim Ad Hoc` Ethics Code | Ketua MA & Dewan PFII | Issuance of `RPerpres Kelembagaan` | Vetting & Ethics SOP approved |
| **P0** | Validate MA e-Court integration vs modular PFII DCMS (`PROC-01` to `PROC-05`) | IT MA & Enterprise Architect | `08_ENTERPRISE_ARCHITECTURE.md` | Architecture Decision Record (ADR) |
| **P1** | Complete `UU 27/2022 (PDP)` Data Protection Impact Assessment & WORM Vault design | CISO / AI Assurance Lead | ADR | Security & PDP sign-off |
| **P1** | Launch BSDK Intensive Training Cohort 1 (Common Law, Financial Law, Legal English) | BSDK MA RI (IJC) | Phase 1 competency baseline | Cohort 1 enrolled |
| **P2** | Run Bilingual AI/RAG Citation-Verification Benchmark on `UU 6/2026` + international principles | AI Assurance & Knowledge Eng | Knowledge Graph v1.0 | Benchmark report (`0%` unverified citations) |

---

## Phase 3: Days 61–90 (9 Feb 2027 – 10 Mar 2027) — Statutory Deadline Gate & Pilot Staging

| Priority | Action Item | Owner (Proposed) | Dependency | Output / Gate |
| :--- | :--- | :--- | :--- | :--- |
| **P0** | **19 Feb 2027 (`Pasal 72`) Gate:** Issue implementing regulations & submit `Peraturan Pengadilan PFII` for `Ketua MA` approval (`Pasal 44(7)`) | Presiden / Kemenkeu / Ketua Pengadilan PFII / Ketua MA | Appointment of `Ketua Pengadilan PFII` | Binding `Peraturan Pengadilan PFII` |
| **P0** | Deploy staging environment for Bilingual e-Filing, Arbitration Screening (`Pasal 37`), & Virtual Hearing | Digital Court Team | ADR & Security sign-off | Staging UAT passed |
| **P1** | Execute PN Jakarta Pusat & `Lembaga Arbitrase PFII` coordination protocol (`Penj. Pasal 39(2)(a)`) | Panitera PFII & PN Jakpus | Operational SOP | Non-duplication API/SOP live |
| **P1** | Publish PFII Readiness Maturity Dashboard & Public Research Portal v1.0 | PMO & Research Maintainer | `11_READINESS_MATURITY_MATRIX.csv` | Public transparency baseline |

---

## Phase 4: Days 91–180 (11 Mar 2027 – 8 Jun 2027) — Validation, Simulation & Go-Live

| Priority | Action Item | Owner (Proposed) | Dependency | Output / Gate |
| :--- | :--- | :--- | :--- | :--- |
| **P0** | Independent Penetration Testing, BC/DR Failover Drill (`RPO <= 15m`, `RTO <= 4h`), and `UU PDP` audit | Independent Auditor / CISO | Staging UAT | Level 5 Security validation |
| **P0** | End-to-End Moot Court Simulation (Fast-Track, Urgent Interim Relief `<= 48h`, Appeal, Execution) | Judges, Ad Hoc Judges, Clerks | Cohort 1 certified + Rules active | Operational Readiness Sign-off |
| **P1** | **Go-Live Readiness Gate:** Confirm `>= 80%` core capabilities at `Level 4 (Implemented)` or `Level 5` | Ketua Pengadilan PFII & Ketua MA | All P0 gates green | PFII Court Operational Launch |
