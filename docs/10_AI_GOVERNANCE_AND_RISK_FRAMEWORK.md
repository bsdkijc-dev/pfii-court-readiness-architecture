# 10 — AI Governance, Neuro-Symbolic RAG & Risk Assurance Framework

**Status:** `PROPOSED_POLICY`  
**Legal & Compliance Anchors:** `UU Nomor 6 Tahun 2026` (`Pasal 39(6)`, `Pasal 40`, `Pasal 44(5)`, `Pasal 67(3)–(4)`), `UU Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi` (`Pasal 10` on automated decision-making), `UUD 1945 Pasal 24`.

---

## 1. Non-Negotiable Prohibitions (Red Lines)

1. **Zero Autonomous Adjudication:** AI systems **shall never** decide case outcomes, calculate binding damages, or issue judicial orders.
2. **Zero Unreviewed Judicial Recommendations:** Any AI-generated issue summary, comparative law note, or draft text must carry an explicit `DRAFT_UNVERIFIED` watermark until reviewed and signed off by a human Judicial Assistant or Judge.
3. **Zero Fabricated Citations:** Every legal citation returned by RAG must resolve to a verified `provision_id` or `instrument_id` in the PFII Legal Knowledge Graph (`09_DATA_AND_KNOWLEDGE_GRAPH_SCHEMA.json`).
4. **Zero Uncontrolled Processing of Confidential Cases:** Sealed filings (`Pasal 44(5)`) and PII (`UU 27/2022`) must **never** be sent to external/public LLM APIs.
5. **Zero Unauthorized Training on Court Data:** Protected court dockets, submissions, and deliberation notes **shall never** be used to fine-tune or train foundation models without explicit statutory and Supreme Court authorization.

---

## 2. Neuro-Symbolic & Structured Retrieval Architecture

To support judges applying both Indonesian *lex specialis* (`Pasal 71`) and international *common law* / financial principles (`Pasal 67(3)–(4)`), the framework combines:
- **Symbolic Layer (`Neo4j` Legal Knowledge Graph):** Enforces deterministic constraints—temporal validity (`effective_from`/`effective_to`), hierarchy of norms (`UUD 1945` > `UU 6/2026` > `Peraturan Dewan/LPJK/Pengadilan PFII`), and `LAW_IN_FORCE` vs `INTERNATIONAL_BENCHMARK` separation.
- **Semantic Layer (`Qdrant` Vector Store):** Bilingual (EN/ID) dense + sparse hybrid retrieval over verified statutory texts, official explanatory notes, and curated international commercial court jurisprudence.
- **Citation Validation Gate:** Post-generation verifier checks every extracted article/case reference against the Knowledge Graph; any unmatched citation is blocked and flagged before reaching the user.

---

## 3. Use-Case Risk Tiering & Assurance Controls

| AI Capability | Risk Tier | Permitted Use | Mandatory Human & Technical Control |
| :--- | :--- | :--- | :--- |
| **Structured Legal Search & KG Retrieval** | Low | Bilingual statute/rule lookup (`Pasal 66`, `Pasal 67`) | Provenance link + `verification_status` badge |
| **Citation Validation** | Low | Checking briefs/drafts for broken or superseded article refs | Deterministic graph lookup |
| **Document Classification & Issue Extraction** | Medium | Intake triage (`PROC-02`), financial sector tagging (`Pasal 5`) | Panitera Muda human confirmation |
| **Comparative Law Analysis & Summarization** | Medium–High | Comparing SICC/DIFC/common-law principles (`Pasal 67(3)`) | Mandatory source-text side-by-side view; never binding |
| **Draft Assistance (Procedural Orders / Memos)** | High | Internal clerk/judge memo scaffolding | Air-gapped/VPC deployment; mandatory judge sign-off |

---

## 4. Model Evaluation & Audit Metrics

- **Citation Precision & Recall:** `100%` of generated citations must exist in the verified corpus (`0%` hallucination tolerance, benchmarked using `JDCL Legal AI Citation Benchmark` methodology).
- **Confidentiality Isolation:** Periodic red-team/leakage scans (aligned with `Court Security Architecture: leak scan` pattern) verifying zero cross-case retrieval leakage.
- **Audit Logging:** Every prompt, retrieved chunk ID, model version, and human reviewer ID logged immutably for internal judicial audit.
