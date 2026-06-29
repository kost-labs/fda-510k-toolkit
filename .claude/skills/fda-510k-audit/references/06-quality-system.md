# Quality System — Design Controls and Documentation

**Purpose:** Describes 21 CFR 820.30 design controls as updated by the Quality Management System Regulation (QMSR), the relationship between DHF, DMR, and DHR, and the requirements traceability matrix, providing a checklist of required artifacts for a 510(k) submission.

> Written against FDA guidance current as of 2026-06. Verify currency and any FDA consensus-standard recognition numbers against live FDA sources before relying on them.

---

## Table of Contents

1. [Governing Regulation and Standards](#1-governing-regulation-and-standards)
2. [QMSR Transition](#2-qmsr-transition)
3. [Design Controls — 21 CFR 820.30 Overview](#3-design-controls--21-cfr-82030-overview)
4. [Design Control Subsections (b)–(j)](#4-design-control-subsections-bj)
5. [DHF, DMR, and DHR — Definitions and Distinctions](#5-dhf-dmr-and-dhr--definitions-and-distinctions)
6. [Requirements Traceability Matrix](#6-requirements-traceability-matrix)
7. [ISO 13485:2016 Alignment](#7-iso-134852016-alignment)
8. [Required artifacts](#8-required-artifacts)

---

## 1. Governing Regulation and Standards

| Source | Status |
|--------|--------|
| **21 CFR 820.30** | Design controls regulation; retained and cross-referenced under QMSR. Verify current eCFR text at `ecfr.gov` before citing. |
| **QMSR (Quality Management System Regulation)** | Final rule published February 2, 2024 (89 FR 7496, FR Doc 2024-01709); **compliance required February 2, 2026**. Incorporates ISO 13485:2016 by reference and renames Part 820. |
| **ISO 13485:2016** | Quality management systems — requirements for regulatory purposes; incorporated into QMSR. FDA-recognized — verify recognition number live at the FDA Recognized Consensus Standards Database. |

---

## 2. QMSR Transition

The QMSR final rule, effective February 2, 2026, harmonizes Part 820 with ISO 13485:2016. Key changes affecting design controls documentation:

- The QSIT (Quality System Inspection Technique) was withdrawn; the compliance program is now QMSR Compliance Program 7382.850.
- Design controls under 820.30 are retained as FDA-specific requirements cross-referenced in the QMSR structure.
- ISO 13485:2016 Clause 7.3 ("Design and development") is the international counterpart to 820.30. Under QMSR, manufacturers may satisfy FDA design control requirements through conformance to ISO 13485:2016 where provisions align.
- FDA-specific retained provisions include: 820.1 (scope), 820.3 (definitions), 820.7 (incorporation by reference), 820.10 (cross-references to MDR Part 803, corrections/removals Part 806, tracking Part 821, UDI Part 830), 820.35 (records — control of records; note that complaint-handling under QMSR is incorporated via ISO 13485:2016 Clause 8.2.2 rather than governed directly by 820.35), and 820.45 (labeling and packaging controls). **This retained-provision list is drawn from secondary analysis of the QMSR final rule; confirm the exact retained sections and their scope against the amended 21 CFR Part 820 (effective Feb 2, 2026) in the eCFR before relying on it.**

> **Live verification:** Verify the exact scope of QMSR-retained FDA-specific provisions against the current eCFR and the QMSR landing page at `fda.gov/medical-devices/postmarket-requirements-devices/quality-management-system-regulation-qmsr` before relying on any provision for submission purposes.

---

## 3. Design Controls — 21 CFR 820.30 Overview

21 CFR 820.30 requires manufacturers to establish and maintain design controls for **Class II and Class III devices**, and for certain Class I devices, to ensure that specified design requirements are met. Design controls apply throughout the design and development phase and must be documented in the **Design History File (DHF)**.

A Special 510(k) relies explicitly on design controls as the primary evidence of substantial equivalence for own-device modifications (per the Special 510(k) Program guidance, September 13, 2019). For Traditional and Abbreviated 510(k)s, design controls documentation supports the performance and safety claims in the submission.

---

## 4. Design Control Subsections (b)–(j)

The subsections of 820.30 establish sequential, documented phases of design and development:

### (b) Design and Development Planning

Each manufacturer must establish and maintain plans that describe or reference the design and development activities, define responsibilities, and identify interfaces between different groups or activities. Plans must be reviewed, updated, and approved as design and development evolves.

### (c) Design Input

Requirements relating to a device, including functional, performance, and safety requirements, must be documented and approved by a designated individual. Incomplete, ambiguous, or conflicting requirements must be resolved before design work proceeds. Design inputs form the baseline for verification.

### (d) Design Output

Design outputs are the results of each design phase and the total finished design — typically specifications, drawings, procedures, and work instructions. Outputs must be documented before release and must:
- Meet design input requirements
- Contain acceptance criteria
- Identify design outputs critical to proper functioning and safety

### (e) Design Review

Formal documented reviews of design results must be planned and conducted at appropriate stages. Each review must include:
- At least one individual who does not have direct responsibility for the stage being reviewed (**independent reviewer requirement**)
- Representatives from all functions concerned with the design stage
- A specialist if needed

Results and any follow-up actions must be documented in the DHF.

### (f) Design Verification

Verification must confirm that the design output meets the design input requirements. Verification methods, results, and conclusions must be documented. Verification is distinct from validation — it answers "did we build the design correctly?" not "did we build the right device?"

### (g) Design Validation

Validation must ensure that devices conform to defined user needs and intended uses. Validation must include:
- Testing under actual or simulated use conditions using **initial production units**, lots, or batches
- Results documented and approved
- **Software validation and risk analysis** where applicable (explicitly required under 820.30(g))

> **Software validation:** For device software functions, software validation under 820.30(g) includes functional testing, performance testing, and the integration of risk analysis results (ISO 14971) into the validation conclusion. The June 2023 software guidance (Docket FDA-2021-D-0775) provides detailed expectations for software documentation submitted to FDA.

### (h) Design Transfer

Procedures for transferring the design to production must ensure that design documents translate correctly into production specifications. Transfer activities must be verified and documented.

### (i) Design Changes

Changes to a design — including those made during production — must be identified, documented, reviewed (with independent review where appropriate), verified, validated (as appropriate), and approved before implementation. A design change assessment must determine whether a design change to a cleared device triggers a new 510(k).

### (j) Design History File

The DHF must contain — or reference — sufficient records to demonstrate that the design was developed in accordance with the design plan (see Section 5 below).

---

## 5. DHF, DMR, and DHR — Definitions and Distinctions

These three mandatory quality records are distinct and serve different purposes:

| Record | Regulatory basis | Content | Answers |
|--------|-----------------|---------|---------|
| **DHF** — Design History File | 21 CFR 820.30(j) | Records documenting how the device was designed: plans, inputs, outputs, reviews, verification, validation, transfer, changes | "How did we design it?" |
| **DMR** — Device Master Record | 21 CFR 820.181 | The manufacturing recipe: device specifications, production process specifications, QA procedures, packaging and labeling specifications, installation and servicing instructions | "How do we build it?" |
| **DHR** — Device History Record | 21 CFR 820.184 | Production execution evidence for each lot or unit: dates, quantities, acceptance activity records, labels used, UDI/control numbers | "What happened when we built this unit/lot?" |

> **ISO 13485:2016 equivalents:** The DHF maps to the "Design and Development File" (ISO 13485:2016, Clause 7.3.10); the DMR maps to the "Medical Device File" (Clause 4.2.3). The DHR has no direct ISO 13485 counterpart by that name but is encompassed by records required under production control clauses.

### Key distinctions for reviewers

- The **DHF** is a design record, not a product record. It is established at development and typically static after design transfer (updated only for design changes via 820.30(i)).
- The **DMR** is a living document; it must be updated whenever manufacturing specifications, processes, or procedures change.
- The **DHR** is created fresh for each production unit or lot; it provides objective evidence that the DMR was followed.

For a 510(k) submission, the DHF (or evidence of it) is the primary design controls artifact. The DMR and DHR are maintained as quality records but are generally not submitted to FDA unless specifically requested or included in an Abbreviated 510(k) declaration of conformity rationale.

---

## 6. Requirements Traceability Matrix

A Requirements Traceability Matrix (RTM) traces relationships between design stages to demonstrate that requirements were systematically developed, tested, and verified or validated. While a standalone RTM is not explicitly mandated by the June 2023 software guidance, FDA reviewers commonly expect traceability coverage, and IEC 62304 requires traceability across requirements, architecture, and tests.

### Forward traceability (design)

```
User Needs → Design Inputs → Design Outputs → Verification Tests → Validation Tests
```

Each user need must map forward to at least one design input; each input to at least one output; each output to at least one verification test; and the combined verification and validation evidence must demonstrate that user needs and intended uses are met.

### Safety/risk traceability

```
Hazards (ISO 14971) / Risk Controls → Safety Requirements → Design Outputs → Verification/Validation Tests
```

Risk controls identified in the Risk Management File must be traced to corresponding design requirements, and those requirements to the test evidence confirming the controls are implemented and effective.

### Traceability structure

An RTM typically takes the form of a matrix or table with columns for each design stage (user need ID, input ID, output ID, verification test ID, validation test ID) and rows for each requirement or hazard. Cross-reference IDs link back to source documents (SRS, architecture, test reports, risk management file).

---

## 7. ISO 13485:2016 Alignment

Under the QMSR (effective February 2, 2026), ISO 13485:2016 Clause 7.3 defines design and development controls that parallel 820.30:

| ISO 13485:2016 sub-clause | 820.30 counterpart |
|--------------------------|-------------------|
| 7.3.2 Design and development planning | 820.30(b) |
| 7.3.3 Design and development inputs | 820.30(c) |
| 7.3.4 Design and development outputs | 820.30(d) |
| 7.3.5 Design and development review | 820.30(e) |
| 7.3.6 Design and development verification | 820.30(f) |
| 7.3.7 Design and development validation | 820.30(g) |
| 7.3.8 Design and development transfer | 820.30(h) |
| 7.3.9 Control of design and development changes | 820.30(i) |
| 7.3.10 Design and development files | 820.30(j) — DHF |

Manufacturers conforming to ISO 13485:2016 under the QMSR may use Clause 7.3 documentation to satisfy the corresponding 820.30 requirements, provided FDA-specific additions (e.g., independent reviewer requirement in 820.30(e), software validation and risk analysis in 820.30(g)) are explicitly addressed.

---

## 8. Required artifacts

> The audit uses this checklist to verify that the quality system design controls documentation is complete and that DHF, DMR, and DHR are correctly established. Items carry the primary citation.

- [ ] **Design and development plan** — documents activities, responsibilities, interfaces between groups, and schedule; reviewed and updated as design evolves. _Cite: 21 CFR 820.30(b); ISO 13485:2016, Clause 7.3.2._
- [ ] **Design input requirements** — documented and approved requirements (functional, performance, safety) with conflicts resolved before design work; forms the verification baseline. _Cite: 21 CFR 820.30(c); ISO 13485:2016, Clause 7.3.3._
- [ ] **Design output documentation** — design outputs (specifications, drawings, procedures) meet inputs, include acceptance criteria, and identify outputs critical to safety and function; reviewed and approved before release. _Cite: 21 CFR 820.30(d); ISO 13485:2016, Clause 7.3.4._
- [ ] **Formal design review records** — documented reviews at appropriate design stages; each review includes at least one **independent reviewer** (no direct responsibility for the stage under review); results and follow-up actions documented in DHF. _Cite: 21 CFR 820.30(e); ISO 13485:2016, Clause 7.3.5._
- [ ] **Design verification records** — evidence that design outputs meet design input requirements; methods, results, and conclusions documented. _Cite: 21 CFR 820.30(f); ISO 13485:2016, Clause 7.3.6._
- [ ] **Design validation records (including software validation and risk analysis)** — validation conducted under actual or simulated use conditions using initial production units; **software validation and risk analysis** results included; conclusions documented and approved. _Cite: 21 CFR 820.30(g); ISO 13485:2016, Clause 7.3.7._
- [ ] **Design transfer records** — evidence that design documentation translates correctly into production specifications; transfer activities verified and documented. _Cite: 21 CFR 820.30(h); ISO 13485:2016, Clause 7.3.8._
- [ ] **Design change records** — documented assessment, review (independent where appropriate), verification, and validation of design changes; change determination as to whether a new 510(k) is triggered. _Cite: 21 CFR 820.30(i); ISO 13485:2016, Clause 7.3.9._
- [ ] **Design History File (DHF)** — master compilation containing or referencing all records demonstrating the design was developed per the design plan. _Cite: 21 CFR 820.30(j); ISO 13485:2016, Clause 7.3.10._
- [ ] **Device Master Record (DMR)** — manufacturing recipe including device specifications, process specifications, QA procedures, packaging/labeling specifications, installation/servicing instructions; maintained and controlled. _Cite: 21 CFR 820.181; QMSR (effective Feb 2 2026)._
- [ ] **Device History Record (DHR)** — per-unit or per-lot production execution evidence: dates, quantities, acceptance records, label used, UDI/control numbers. _Cite: 21 CFR 820.184; QMSR (effective Feb 2 2026)._
- [ ] **Requirements Traceability Matrix (RTM)** — bidirectional traceability from user needs through design inputs, design outputs, verification tests, and validation tests; safety/risk traceability from hazards/risk controls (ISO 14971) through requirements and test evidence. _Cite: 21 CFR 820.30(b)–(g); IEC 62304:2006+AMD1:2015, Clauses 5.2–5.7 (traceability obligations); ISO 13485:2016, Clause 7.3._

---

*End of `06-quality-system.md`*
