# 08 — Digital Court Enterprise Architecture

**Status:** `PROPOSED_POLICY`  
**Design Principles:** Open standards, zero vendor lock-in, modular microservices, cryptographic auditability, `UU Nomor 27 Tahun 2022 (PDP)` compliance, and validated-only integration with existing Supreme Court systems (`PERMA 7/2022`).

---

## 1. Logical Enterprise Architecture (5-Layer Stack)

```mermaid
flowchart TB
    L1["Layer 1: Bilingual Access & Channels — EN/ID e-Court Portal, Counsel Portal, Virtual Hearing Studio"]
    L2["Layer 2: Core Judicial & Registry Services — Intake, Jurisdiction Triage, Conflict Check, DCMS, Execution"]
    L3["Layer 3: Knowledge & AI Assurance — Neo4j Legal Knowledge Graph, Qdrant Vector DB, Citation Validator"]
    L4["Layer 4: Data, Evidence & Records — WORM Evidence Vault, Case DB, Audit Ledger, Redaction Engine"]
    L5["Layer 5: Security, IAM & Infrastructure — Zero-Trust IAM/OIDC, HSM/e-Sign, Sovereign Cloud/On-Prem, DR/BCP"]
    L1 --> L2 --> L3 --> L4 --> L5
```

---

## 2. Application & Integration Architecture

- **Modular Application Suite:**
  1. **PFII e-Filing & Case Portal:** Bilingual (English-first per `Pasal 66`, Indonesian mirror), supporting `e-Filing`, `e-Payment` (multi-currency/FX per `Pasal 69`), `e-Summons`, and counsel admission registry (`Pasal 43(1)`).
  2. **Digital Case Management System (DCMS):** Track-based workflows (Fast, Summary, Ordinary, Insolvency, Regulatory, Appeal), conflict-of-interest graph, and panel scheduler enforcing `Pasal 39(11)`.
  3. **Virtual Hearing & Transcription Suite:** WebRTC/SIP-standard encrypted video conferencing with real-time bilingual captioning and time-coded transcripts.
  4. **Legal Knowledge & RAG Workbench:** Read-only research assistant grounded in `Neo4j` + `Qdrant` (reusing open-source patterns from IJC `JPAIS`), isolated from confidential case files unless authorized.
- **Integration Architecture (Validated-Only Policy):**
  - **No unverified assumptions:** Existing Mahkamah Agung systems (e-Court / SIPP) **must not** be assumed directly API-compatible without a formal integration validation sprint.
  - **Open API Gateway (REST / OpenAPI 3.1 + JSON Schema):** Decouples PFII DCMS from external interfaces:
    - *MA RI Interface:* `Pasal 39(3)` narrow cassation dossier transfer & anonymized statistics.
    - *PN Jakarta Pusat Interface:* Read-only arbitration enforcement de-duplication check (`Penjelasan Pasal 39(2)(a)`).
    - *Lembaga Arbitrase PFII & LPJK PFII:* Reference data sync for licensed entities (`Pasal 5`) and arbitral referrals (`Pasal 37`).

---

## 3. Data, Digital Evidence & Records Management

- **Digital Evidence Vault (`Pasal 44(5)–(6)`):**
  - Write-Once-Read-Many (WORM) object storage (S3-compatible with Object Lock).
  - Every uploaded exhibit receives a **SHA-256 hash**, RFC 3161 trusted timestamp, and chain-of-custody ledger entry.
- **Records Management & Redaction:**
  - Dual classification: `PUBLIC_ANONYMIZED` vs `SEALED_CONFIDENTIAL` (`Pasal 44(5)` confidentiality orders).
  - Automated PII/trade-secret redaction pipeline prior to public judgment publication (`Pasal 33(2)` transparency balance).

---

## 4. Identity, Cybersecurity, Business Continuity & Disaster Recovery

- **Identity & Access Management (IAM):** OpenID Connect (OIDC) / SAML 2.0 with hardware-token MFA for judges, clerks, and foreign *ad hoc* judges; Attribute-Based Access Control (ABAC) enforcing case-level sealing.
- **Cybersecurity & `UU 27/2022 (PDP)` Compliance:**
  - End-to-end TLS 1.3 in transit; AES-256-GCM at rest with customer-managed keys (HSM).
  - Cross-border data transfer controls (`UU PDP`) for foreign *ad hoc* judges and international parties accessing the portal from abroad.
  - Immutable SIEM audit logs retained for >= 10 years.
- **Business Continuity & Disaster Recovery (BC/DR):**
  - **RPO:** `<= 15 minutes` (synchronous/near-synchronous replication across sovereign Indonesian availability zones).
  - **RTO:** `<= 4 hours` for core DCMS and Urgent Interim Relief (`Pasal 44(3)`) queue.
  - Semi-annual chaos/failover drills and independent penetration testing prior to launch.
