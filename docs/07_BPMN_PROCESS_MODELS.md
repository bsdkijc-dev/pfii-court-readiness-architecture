# 07 — BPMN 2.0-Compatible Process Models & Mermaid Diagrams

**Status:** `PROPOSED_POLICY`  
**Scope:** Visual and BPMN 2.0-compatible process flows for the PFII Court end-to-end lifecycle (`PROC-01` through `PROC-15`), highlighting statutory gates under **UU Nomor 6 Tahun 2026**.

---

## 1. End-to-End Case Intake, Screening & Allocation (`PROC-01` to `PROC-05`)

```mermaid
flowchart TD
    A(["Start: e-Claim Submitted (EN/ID)"]) --> B["PROC-01: Digital Intake & KYC + Counsel Check (Pasal 43(1))"]
    B --> C{"Format & Fee Complete?"}
    C -- No --> C1["5-Day Cure Queue / Temp Admission Desk"]
    C1 --> B
    C -- Yes --> D["PROC-02: Jurisdiction & Admissibility Screening"]
    D --> E{"Criminal Matter? (Pasal 39(4))"}
    E -- Yes --> E1(["Refer to Pengadilan Negeri"])
    E -- No --> F{"Valid Arbitration Agreement? (Pasal 37)"}
    F -- Yes --> F1(["Decline Jurisdiction -> Lembaga Arbitrase PFII"])
    F -- No --> G{"Arbitral Enforcement Already at PN Jakpus?"}
    G -- Yes --> G1(["Dismiss Duplicate (Penj. Pasal 39(2)(a))"])
    G -- No --> H["PROC-03: Case Registration & Track Assignment"]
    H --> I["PROC-04: Automated & Manual Conflict Check"]
    I --> J{"Conflict Found?"}
    J -- Yes --> J1["Recusal & Re-allocation"] --> I
    J -- No --> K["PROC-05: Panel Allocation (Min 1 Hakim Agung, Pasal 39(11))"]
    K --> L(["Proceed to Case Management Conference (PROC-06)"])
```

---

## 2. Urgent Interim Relief & Adjudication Lifecycle (`PROC-06` to `PROC-11`)

```mermaid
flowchart TD
    A(["CMC & Procedural Timetable (PROC-06)"]) --> B{"Urgent Interim Application? (Pasal 44(3))"}
    B -- Yes --> C["PROC-08: Urgent Duty Judge Review (<= 48h)"]
    C --> D["Issue Asset Freeze / Sita Jaminan / Protection Order"]
    D --> E["7-Day Inter Partes Return Hearing"]
    B -- No --> F["PROC-07: Issues, Applicable Law (Pasal 67) & WORM e-Evidence"]
    E --> F
    F --> G["PROC-09: Bilingual Hearing (Remote / Hybrid) & Transcript"]
    G --> H["PROC-10: Judicial Deliberation (Human-Only Decision)"]
    H --> I["PROC-11: Judgment Drafting + Citation Audit + e-Signature"]
    I --> J(["Judgment Issued (EN/ID) & Published / Redacted"])
```

---

## 3. Appeal, Narrow Cassation & Enforcement (`PROC-12` to `PROC-15`)

```mermaid
flowchart TD
    A(["First Instance Judgment Issued"]) --> B{"Appeal Filed?"}
    B -- Yes --> C["PROC-12: Appellate Panel (3 or 5 Judges, Min 1 Hakim Agung)"]
    C --> D{"Refusal of Int'l Arbitral Award Tied to National Interest? (Pasal 39(3))"}
    D -- Yes --> E["Narrow Cassation to Mahkamah Agung RI"]
    D -- No --> F["Final & Binding — No Cassation / No PK (Pasal 39(12))"]
    B -- No --> F
    E --> G["PROC-13: Writ of Execution (Pasal 44(2)) & Cross-Border Assistance (Pasal 44(4))"]
    F --> G
    G --> H["PROC-14: WORM Archiving & Retention"]
    H --> I(["PROC-15: Anonymized KPI & Knowledge Graph Feedback"])
```

---

## 4. BPMN 2.0 Element Mapping Summary

| BPMN 2.0 Element | PFII Court Implementation |
| :--- | :--- |
| **Pools / Lanes** | Pool 1: *Parties & Counsel*; Pool 2: *PFII Court* (Lanes: Intake/Registry, Duty Judge, First Instance Panel, Appellate Panel, Juru Sita, Knowledge/AI Support); Pool 3: *External* (`Lembaga Arbitrase PFII`, `PN Jakarta Pusat`, `Mahkamah Agung RI`). |
| **Message Flows** | Encrypted API / AS4-style messages between Parties ↔ e-Court Portal; PFII Registry ↔ PN Jakarta Pusat (arbitration non-duplication); PFII Court ↔ MA RI (narrow `Pasal 39(3)` cassation). |
| **Boundary Timer Events** | `48h` urgent interim relief SLA; `3 business days` jurisdiction screening SLA; `5-day` filing cure timer; `7-day` ex parte return hearing timer. |
| **Error / Escalation Events** | `Pasal 37` arbitration bar; `Pasal 39(4)` criminal referral; `Pasal 41(8)(b)` per-case *ad hoc* expertise escalation. |
