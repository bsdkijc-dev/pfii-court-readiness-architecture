# 04 — Proposed Institutional Organization Options & Governance Architecture

**Status:** `PROPOSED_POLICY` (For Supreme Court & PFII Leadership Validation — **not** an approved institutional structure)  
**Primary Statutory Anchor:** UU Nomor 6 Tahun 2026 (`Pasal 10–34`, `Pasal 35–37`, `Pasal 38–45`) ([Ortax](https://datacenter.ortax.org/ortax/aturan/show/27312))

---

## 1. Constitutional & Statutory Design Principles

1. **Embedded Yet Managerially Autonomous (`Pasal 38(2)–(3)`):** Pengadilan PFII is a specialized court within the general judicature under Mahkamah Agung RI, yet independently manages its cases, registry (*kepaniteraan*), operations, administration, budget, HR, technology, facilities, and execution.
2. **Strict Separation of Judicial Power from Executive/LP PFII Administration (`Pasal 45(2)–(3)`):** Although operational funding originates from `LP PFII` (`Pasal 45(1)`) and remuneration/unit-cost standards are set by `Dewan PFII` (`Pasal 45(5)`), budget allocation **must not** influence judicial independence (`Pasal 45(3)`).
3. **Two-Tier Finality with Supreme Court Anchor (`Pasal 39(7)–(12)`):** First Instance (3-judge panel) and Appellate Division (3- or 5-judge panel), each containing at least **1 Supreme Court Justice (`Hakim Agung`)** (`Pasal 39(11)`). No cassation or PK from Appellate decisions (`Pasal 39(12)`), except narrow cassation on refusal of international arbitral award enforcement tied to national interest (`Pasal 39(3)`).

---

## 2. Three Proposed Institutional Operating Models

| Dimension | Option A: Embedded Specialized Chamber (Lean MA-Anchored) | Option B: Autonomous Modular Financial Court (Recommended) | Option C: Dual-Hub Shared Services (Multi-PFII Federation) |
| :--- | :--- | :--- | :--- |
| **Core Structure** | Single PFII Court seat in primary PFII zone; shares MA IT/HR back-office via SLA. | Independent PFII Court Secretariat & Registry (`Pasal 38(3)`) with dedicated Judicial, Registry, Knowledge/AI, and Digital divisions. | Central Appellate & Knowledge Hub + Regional First-Instance Chambers (supports `Pasal 3(2)` allowing >1 PFII location). |
| **Governance Interface** | Heavy reliance on MA Dirjen Badilum & Sekretaris MA. | Clean `Ketua Pengadilan PFII` dual-reporting: judicial to `Ketua MA`, fiscal/budget coordination to `LP PFII` / `Dewan PFII`. | Federated governance across multiple PFII zones under one `Ketua Pengadilan PFII`. |
| **Cost & Speed to Launch** | Low cost; fastest if MA e-Court suffices, but **high risk** of Indonesian-only legacy friction. | Moderate cost; meets `Pasal 38(3)` & `Pasal 66` (English) cleanly within 180-day build. | High initial complexity; premature before first PFII location is designated (`RPP Penetapan PFII`). |
| **Independence & Risk** | Risk of blurring `Pasal 38(3)` managerial autonomy. | **Best balance** of `Pasal 38(3)` autonomy, `Pasal 45(3)` firewall, and MA judicial unity. | Complex cross-zone panel scheduling. |

**Recommendation:** Adopt **Option B (Autonomous Modular Financial Court)** for Day-1 readiness, designed with modular APIs so it can scale into **Option C** if Government designates multiple PFII zones under `Pasal 3(2)`.

---

## 3. Proposed Organizational Units (Option B)

1. **Judicial Leadership & Chambers (`Pimpinan & Majelis Hakim`)**
   - `Ketua Pengadilan PFII` (Supreme Court Justice or eligible appointee per `Pasal 41(5)`): overall judicial/administrative supervision (`Pasal 43(2)`), strategy/budget (`Pasal 43(3)`), counsel admission/discipline (`Pasal 43(1)`), panel assignment (`Pasal 39(8)`).
   - `Wakil Ketua` (may be *Hakim Ad Hoc* per `Pasal 41(6)`).
   - **Divisions (`Pasal 43(4)`):** (i) Banking, Capital Markets & Derivatives Division; (ii) Islamic Finance & Trust/Wealth Division (`Pasal 6`); (iii) Insolvency & Restructuring Division (`Pasal 39(1)(e)`); (iv) Regulatory Review & Arbitration Enforcement Division (`Pasal 39(1)(g)`, `Pasal 39(2)(a)`); (v) Appellate Division (`Pasal 39(7)`).
2. **Independent Registry (`Kepaniteraan PFII`)**
   - `Panitera` + Deputy Registrars for e-Filing/Intake, Case Management Conferences, Hearings/Digital Evidence, and `Juru Sita` (Execution & Cross-Border Service).
3. **Secretariat & Corporate Services (`Kesekretariatan PFII`)**
   - `Sekretaris`: Finance & LP PFII Budget Liaison (`Pasal 45`), HR & Ad Hoc Judge Administration, Facilities, Internal Audit & Quality Assurance.
4. **Digital Court, Cybersecurity & Records Directorate**
   - Enterprise Architecture, e-Litigasi & Remote Hearing Ops, WORM Evidence Vault, `UU PDP` Compliance.
5. **Legal Research, Knowledge Graph & AI Assurance Unit**
   - Bilingual Legal Researchers, Knowledge Engineers, AI Oversight Officers (supporting `Pasal 67(3)–(4)` *common law* & international standards research).
6. **BSDK / IJC Liaison & International Cooperation Desk**
   - Judicial/clerk training pipeline, SIFoCC / foreign court MoGs (`Pasal 44(4)`), and `Lembaga Arbitrase PFII` procedural interface (`Pasal 35–37`).

---

## 4. Decision Rights & Governance Firewalls

| Decision Domain | Decision Maker | Consultation / Approval | Legal Basis |
| :--- | :--- | :--- | :--- |
| Nomination of `Ketua` & `Wakil Ketua` | `Dewan PFII` → `Ketua MA` → `Presiden` | `Ketua MA` vets integrity, competence, independence | `Pasal 41(2)` & Penjelasan |
| Appointment of `Hakim` (Agung & Ad Hoc) | `Ketua Pengadilan PFII` → `Presiden` | `Ketua MA` assigns `Hakim Agung`; `Dewan PFII` registers per-case WNA *ad hoc* | `Pasal 41(3), (9)` |
| Procedural Rules & Court Formations | `Ketua Pengadilan PFII` | **Mandatory approval by `Ketua MA`** | `Pasal 41(10)`, `Pasal 44(7)` |
| Counsel Admission & Discipline | `Ketua Pengadilan PFII` | Bar/counsel consultation (rules-based) | `Pasal 43(1)` |
| Operational Budget Allocation | `LP PFII` / `Dewan PFII` (funding) → `Ketua Pengadilan PFII` (execution) | **Firewall:** `LP PFII` cannot direct case outcomes or panel budgets | `Pasal 45(1)–(5)` |
| Case Outcome, Interim Relief, Execution | `Majelis Hakim Pengadilan PFII` | Independent; no external interference (`Pasal 2(m)`, `Pasal 39`) | `UUD 1945 Pasal 24`, `UU 6/2026` |
