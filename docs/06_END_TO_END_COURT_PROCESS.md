# 06 — End-to-End PFII Court Business Process Architecture (15-Stage Lifecycle)

**Status:** `PROPOSED_POLICY` (BPMN 2.0-aligned operational specification)  
**Legal Basis:** UU Nomor 6 Tahun 2026 (`Pasal 37`, `Pasal 39`, `Pasal 41`, `Pasal 43`, `Pasal 44`, `Pasal 66`, `Pasal 67`) & `PERMA 7/2022` baseline.

---

## Lifecycle Overview

| Process ID | Stage | Trigger | Primary Actor | Key Decision | Target SLA (Proposed) | Primary System |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **PROC-01** | Filing & Digital Intake | Claimant submits e-Claim + KYC | Claimant Counsel / Intake Clerk | Format & fee completeness | `< 4 hours` (auto-ack) | PFII e-Court Portal |
| **PROC-02** | Jurisdiction & Admissibility Screening | Intake complete | Panitera Muda / Duty Judge | `Pasal 39` fit? Valid arbitration clause (`Pasal 37`)? PN Jakpus duplicate? | `<= 3 business days` | DCMS Screening Engine |
| **PROC-03** | Case Registration | Admissibility passed | Panitera | Track assignment (Fast / Summary / Ordinary / Insolvency / Regulatory) | `<= 24 hours` | PFII Case Registry |
| **PROC-04** | Conflict Checking | Case registered | Registry + Ethics Officer | Judge/counsel conflict disclosure clear? | `<= 2 business days` | Conflict & Ethics Graph |
| **PROC-05** | Assignment & Allocation | Conflict check clear | Ketua Pengadilan PFII | Panel composition (3 FI / 3–5 Appeal; min 1 `Hakim Agung`) | `<= 2 business days` | Panel Allocation Module |
| **PROC-06** | Case Management Conference (CMC) | Defense/appearance filed | Presiding Judge (`Hakim Ketua Majelis`) | Procedural timetable, applicable law (`Pasal 67`), confidentiality order | `<= 14 days` post-service | Virtual Hearing / DCMS |
| **PROC-07** | Issues & Evidence Management | CMC Order issued | Parties / Judicial Assistants | Document production, expert determination, e-evidence admissibility | Per CMC timetable | WORM Evidence Vault |
| **PROC-08** | Interim Applications | Urgent motion (`Pasal 44(3),(5)`) | Duty Judge / Panel | Grant/deny asset freeze, *sita jaminan*, or interim protection | `<= 48 hours` (urgent) | Urgent Relief Queue |
| **PROC-09** | Hearing & Digital Evidence | Pre-trial complete | Majelis Hakim / Interpreters | Oral/remote hearing, witness/expert examination, bilingual transcript | Per track SLA | Virtual Hearing Studio |
| **PROC-10** | Deliberation | Hearing closed | Majelis Hakim | Majority/unanimous decision; applicable law & *common law* reasoning | `<= 14–30 days` | Secure Judicial Chamber |
| **PROC-11** | Judgment Drafting & Issuance | Deliberation concluded | Majelis Hakim + Panitera | Issue signed e-Judgment (EN/ID); apply redactions (`Pasal 44(5)`) | `<= 7 days` post-delib | Judgment Editor + KMS |
| **PROC-12** | Appeal (and Narrow Cassation) | Notice of Appeal filed | Appellate Panel (3 or 5 judges) | Affirm/reverse/remand (`Pasal 39(12)` final; `Pasal 39(3)` arbitration exception) | `<= 60–90 days` | Appellate DCMS |
| **PROC-13** | Recognition & Enforcement | Execution/recognition petition | Panitera / Juru Sita / Domestic PN | Issue writ of execution (`Pasal 44(2)`); verify arbitration award (`Pasal 39(2)(a)`) | `<= 5 business days` | Execution Dispatch |
| **PROC-14** | Archiving | Final disposition & execution | Records Manager | Classify public vs sealed; lock WORM retention | `<= 10 business days` | Records & Archive Vault |
| **PROC-15** | Analytics & Feedback | Case closed / quarterly cycle | PMO / Policy Analyst | Publish anonymized KPIs & feed Knowledge Graph | Monthly / Quarterly | Open Justice Dashboard |

---

## Detailed Process Specifications (Controls, Risks, KPIs & Exception Paths)

### PROC-01: Filing and Digital Intake
- **Input:** Statement of Claim (English per `Pasal 66`), contract/instrument, corporate KYC, counsel admission ID (`Pasal 43(1)`), e-Payment.
- **Control:** Cryptographic timestamping, malware/hash scan, automated counsel-standing check.
- **Risk:** Unregistered foreign counsel filing; incomplete corporate beneficial-ownership data.
- **KPI:** `>= 99.5%` portal availability; `100%` filings hashed at intake.
- **Exception Path:** Deficient filing placed in 5-day cure queue; unverified foreign counsel routed to `Pasal 43(1)` *pro hac vice* / temporary admission desk.

### PROC-02: Jurisdiction and Admissibility Screening
- **Input:** Intake package, arbitration clause declaration, PN Jakarta Pusat cross-check (for arbitral award enforcement per `Penjelasan Pasal 39(2)(a)`).
- **Control:** Mandatory `Pasal 37` arbitration-agreement gate; `Pasal 39(1)` subject-matter checklist; `Pasal 39(4)` criminal-matter exclusion gate.
- **Risk:** Parallel proceedings in PN Jakarta Pusat or `Lembaga Arbitrase PFII`.
- **KPI:** `100%` arbitration-clause screening accuracy; `0` duplicate enforcement dockets.
- **Exception Path:** If valid arbitration clause exists → stay/dismiss for lack of jurisdiction (`Pasal 37`); if criminal matter → refer to competent `Pengadilan Negeri` (`Pasal 39(4)`).

### PROC-03 to PROC-05: Registration, Conflict Checking & Panel Assignment
- **Control:** Automated 3-hop conflict check (parties, affiliates, counsel, *ad hoc* judges' prior engagements); mandatory `>= 1 Hakim Agung` rule (`Pasal 39(11)`).
- **Risk:** Undisclosed conflict of interest involving WNA/WNI *ad hoc* judges.
- **KPI:** `100%` panels compliant with `Pasal 39(11)`; `0` post-assignment recusal surprises.
- **Exception Path:** If conflict flagged → automatic recusal & re-allocation by `Ketua Pengadilan PFII`; if specialized expertise needed → `Pasal 41(8)(b)` per-case *ad hoc* appointment request.

### PROC-06 to PROC-09: CMC, Evidence, Interim Applications & Hearings
- **Control:** Mandatory CMC timetable (`Pasal 44(1)(f)`); SHA-256 chain-of-custody for e-evidence (`Pasal 44(6)`); bilingual real-time transcription; confidentiality orders (`Pasal 44(5)`).
- **Risk:** Evidence tampering, cross-border service failure, or unauthorized recording of confidential hearings.
- **KPI:** `<= 48h` turnaround on urgent interim relief (`Pasal 44(3)`); `100%` exhibits hash-verified.
- **Exception Path:** Ex parte urgent asset freeze (`Pasal 44(3)`) triggers mandatory return-date hearing within 7 days; remote witness examination via judicial assistance (`Pasal 44(4)`).

### PROC-10 to PROC-15: Deliberation, Judgment, Appeal, Enforcement, Archiving & Analytics
- **Control:** Human-only judicial deliberation (AI restricted to verified research support); citation verification before judgment issuance; finality lock on Appellate judgments (`Pasal 39(12)`); `Pasal 39(3)` national-interest cassation flag.
- **Risk:** Unchecked AI hallucination in research memos; friction in domestic `Pengadilan Negeri` execution of PFII writs.
- **KPI:** `0` unverified citations in published judgments; `>= 85%` First Instance cases disposed within track SLA; `100%` public judgments anonymized/redacted per `Pasal 44(5)`.
- **Exception Path:** If Appellate judgment refuses international arbitral award enforcement on national-interest grounds → route to MA Cassation (`Pasal 39(3)`).
