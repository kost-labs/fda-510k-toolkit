# Software Documentation

**Purpose:** Describes the ten required software documentation elements under FDA's June 2023 guidance, specifies which elements differ by Documentation Level (Basic vs Enhanced), and provides a checklist of required submission artifacts.

> Written against FDA guidance current as of 2026-06. Verify currency and any FDA consensus-standard recognition numbers against live FDA sources before relying on them.

---

## Table of Contents

1. [Governing Guidance](#1-governing-guidance)
2. [Documentation Level: Basic vs Enhanced](#2-documentation-level-basic-vs-enhanced)
3. [The Ten Required Elements](#3-the-ten-required-elements)
4. [Elements That Differ by Documentation Level](#4-elements-that-differ-by-documentation-level)
5. [Traceability and Lifecycle Model](#5-traceability-and-lifecycle-model)
6. [Required artifacts](#6-required-artifacts)

---

## 1. Governing Guidance

**Primary reference:** "Content of Premarket Submissions for Device Software Functions," FDA, issued June 14, 2023 (Docket FDA-2021-D-0775; CDRH GUI00000337). Joint guidance from CDRH, CBER, CDER, and OCP.

- PDF: `fda.gov/media/153781/download`
- Landing page: `fda.gov/regulatory-information/search-fda-guidance-documents/content-premarket-submissions-device-software-functions`
- **Supersedes:** "Content of Premarket Submissions for Software Contained in Medical Devices," May 2005.
- **Transition:** Ended August 14, 2023. eSTAR v4 uses the 2023 Documentation Level model.

This guidance does **not** mandate a specific software development lifecycle model. It does allow a Declaration of Conformity (DoC) to FDA-recognized IEC 62304 in lieu of certain narrative documentation (element VI.G; see Section 3).

---

## 2. Documentation Level: Basic vs Enhanced

### Threshold

| Level | Trigger |
|-------|---------|
| **Enhanced** | Any submission including a device software function where a failure or flaw **could present a hazardous situation** with a **probable risk of death or serious injury** to the patient, user, or others — assessed **pre-mitigation** (before risk controls are applied) |
| **Basic** | Everything else — the software failure/flaw threshold for Enhanced is not met |

### Key Interpretive Points

- **Pre-mitigation assessment:** The Documentation Level is based on potential harm before any risk controls. A device that achieves acceptable residual risk through mitigation is still Enhanced if unmitigated risk could cause probable death or serious injury.
- **"Probable":** Excludes purely hypothetical risks (footnote 29 of the guidance). A plausible failure pathway leading to serious harm qualifies; a speculative chain does not.
- **"Serious injury":** Defined per 21 CFR 803.3(w).
- **All foreseeable hazards:** Must consider reasonably foreseeable misuse and the likelihood of cybersecurity compromise.
- **Whole-device context:** Assess the device as a whole in the context of its intended use, not an isolated module.

### Always-Enhanced (No Rebuttal Available)

- Blood donation transfusion-transmitted infection (TTI) testing software
- Donor and recipient compatibility software
- Automated blood cell separator software (transfusion or manufacturing)
- Blood Establishment Computer Software (BECS)

### Generally-Enhanced (Rebuttable with Documented Rationale)

- Combination-product device constituent parts (21 CFR 3.2(e))
- Class III devices (likely Enhanced, but not automatic; documented rationale may rebut)

### Documentation Level vs IEC 62304 Safety Class

These are assessed independently using different criteria:
- Documentation Level: pre-mitigation assessment against the probable-harm threshold.
- IEC 62304 safety class: based on risk of harm from software failure considering allowable external risk controls (post-AMD1:2015 basis).
- As a rough correlation (not a regulatory rule): IEC 62304 Class A/B roughly aligns with Basic; Class C roughly aligns with Enhanced. FDA requires independent assessment of each.

---

## 3. The Ten Required Elements

The guidance organizes submission software content into ten elements (Table 1, Sections VI.A–VI.J). Unless noted, both Documentation Levels require the same content for a given element.

### VI.A — Documentation Level Evaluation

A statement of the determined Documentation Level (Basic or Enhanced) with the supporting rationale. The rationale must identify the device software functions assessed and explain why the pre-mitigation failure/flaw threshold is or is not met.

_Same for both levels._

### VI.B — Software Description

An overview of the significant features, functions, analyses, inputs, outputs, and hardware platforms. For a modified device, cite the prior submission number and clearly highlight changes from the previously cleared version.

_Same for both levels._

### VI.C — Risk Management File

The submission must include:
- Risk management **plan** (scope, lifecycle stages, risk acceptability criteria reference)
- Risk management **assessment** — typically a tabular hazard analysis mapping: hazards → hazardous situations → initial risk estimates → risk controls → residual risk, with traceability references
- Risk management **report** summarizing the overall residual risk evaluation

References FDA-recognized ISO 14971. See the Risk Management reference file (03-risk-management.md) for detailed requirements.

_Same for both levels._

### VI.D — Software Requirements Specification (SRS)

Specifies user needs and system expectations at the system and subsystem level. Content may include user stories, use cases, mockups, and control flow descriptions. Supports traceability to the Risk Management File, Software Design Specification, architecture documentation, and testing.

_Same for both levels._

### VI.E — System and Software Architecture Design Chart

Diagrams of software modules, layers, interfaces, and relationships. Must address:
- Data inputs and outputs
- Data flow between modules and external systems
- User interactions
- Interactions with external products, IT infrastructure, and peripherals

FDA Appendix B of the guidance provides examples of acceptable architecture representations.

_Same for both levels._

### VI.F — Software Design Specification (SDS)

**This element differs by Documentation Level.**

| Level | Requirement |
|-------|-------------|
| **Basic** | NOT required in the submission. Keep in the Design History File; FDA may request it. |
| **Enhanced** | REQUIRED. Must provide full technical design detail and demonstrate that the design implements **all** SRS requirements, with traceability to the SRS. |

### VI.G — Software Development, Configuration Management, and Maintenance Practices

Describes development lifecycle practices, configuration management (CM), and maintenance.

| Level | Requirement |
|-------|-------------|
| **Basic** | Summary of the lifecycle development plan AND a summary of CM and maintenance practices; **OR** a Declaration of Conformity to FDA-recognized IEC 62304 (covering subclauses 5.1.1–5.1.3, 5.1.6–5.1.9, clause 6, and clause 8). |
| **Enhanced** | Basic content PLUS complete CM and maintenance plan document(s); **OR** a DoC to FDA-recognized IEC 62304 covering subclause 5.1, clause 6, and clause 8. |

_Note: The DoC option requires citing the specific FDA recognition number for the IEC 62304 edition being declared against. Verify the current recognition number live at the FDA Recognized Consensus Standards Database._

### VI.H — Software Testing (V&V)

**This element differs by Documentation Level.**

| Level | Requirement |
|-------|-------------|
| **Both** | Summary of unit, integration, and system testing AND complete **system-level** test protocol (expected results, observed results, pass/fail for each test case) AND system-level test report. |
| **Enhanced (adds)** | Full **unit-level** and **integration-level** test protocols and reports, each with per-case expected/observed results and pass/fail determinations. |

FDA expects executed test protocols with per-case pass/fail evidence, not source code or raw traceability matrices.

### VI.I — Software Version History (Revision Level History)

A table documenting: date, version number, and a brief description of changes compared to the previously tested version. Start at the version subject to design controls (21 CFR 820.30 / QMSR). The last entry must be the final released version with a difference assessment versus the tested version.

_Same for both levels._

### VI.J — Unresolved Anomalies

A table listing known software defects that have not been corrected prior to release. For each anomaly: description, discovery method, root cause analysis, impact on safety and effectiveness, evaluation of the anomaly, and a risk-based rationale for releasing without correction. References ANSI/AAMI SW91 for defect classification guidance.

_Same for both levels._

---

## 4. Elements That Differ by Documentation Level

Only **two** elements have meaningfully different content requirements by level:

| Element | Basic | Enhanced |
|---------|-------|----------|
| **VI.F — SDS** | Not in submission (retained in DHF) | Required in submission |
| **VI.H — Testing** | System-level protocols + reports | System-level PLUS unit and integration protocols + reports |

Element VI.G (development practices) has a difference in completeness — Enhanced requires complete CM and maintenance plan documents, while Basic requires a summary — but the DoC route is available at both levels.

The remaining seven elements (VI.A, VI.B, VI.C, VI.D, VI.E, VI.I, VI.J) have the same content requirements regardless of Documentation Level.

---

## 5. Traceability and Lifecycle Model

### Traceability

The 2023 guidance does **not** require a standalone Requirements Traceability Matrix (RTM) document (the 2005 guidance's separate traceability analysis is no longer required). Traceability is evaluated across the submitted documents: RMF ↔ SRS ↔ architecture ↔ SDS (Enhanced) ↔ test protocols/reports. IEC 62304, when declared against, requires traceability across SRS, design, architecture, and tests.

### Lifecycle Model Flexibility

The guidance does not mandate a specific lifecycle model (waterfall, agile, spiral, etc.). The development practices summary or DoC must be consistent with the actual lifecycle used and must cover planning, configuration management, and maintenance.

---

## 6. Required artifacts

> The audit uses this checklist to verify that each required software documentation element is present, complete, and appropriately scaled to the declared Documentation Level. Items carry the primary citation.

- [ ] **Documentation Level Evaluation (VI.A)** — written statement identifying the level (Basic or Enhanced) with rationale referencing the pre-mitigation failure/flaw threshold and the device's intended use context. _Cite: "Content of Premarket Submissions for Device Software Functions," FDA, June 14, 2023 (media/153781), Section VI.A._
- [ ] **Software Description (VI.B)** — overview covering significant features, functions, analyses, inputs, outputs, and hardware platforms; for modified devices, prior submission number cited and changes highlighted. _Cite: June 14, 2023 guidance (media/153781), Section VI.B._
- [ ] **Risk Management File (VI.C)** — risk management plan, tabular hazard analysis (hazards → hazardous situations → initial risk → controls → residual risk), and risk management report; references FDA-recognized ISO 14971. _Cite: June 14, 2023 guidance (media/153781), Section VI.C; ISO 14971:2019._
- [ ] **Software Requirements Specification / VI.D (SRS)** — specifies user needs and system/subsystem expectations; enables traceability to RMF, architecture, SDS, and testing. _Cite: June 14, 2023 guidance (media/153781), Section VI.D._
- [ ] **System and Software Architecture Design Chart (VI.E)** — module diagrams with data I/O, data flows, user interactions, and external-system interfaces. _Cite: June 14, 2023 guidance (media/153781), Section VI.E._
- [ ] **Software Design Specification / VI.F (SDS) — Enhanced only** — full technical design detail with traceability to all SRS requirements. _Not required in the submission for Basic-level devices (retain in DHF)._ _Cite: June 14, 2023 guidance (media/153781), Section VI.F._
- [ ] **Development, CM, and Maintenance Practices (VI.G)** — at Basic: summary of development plan and CM/maintenance; at Enhanced: complete CM and maintenance plan documents; OR at either level: Declaration of Conformity to FDA-recognized IEC 62304 (verify current recognition number live). _Cite: June 14, 2023 guidance (media/153781), Section VI.G; IEC 62304:2006+AMD1:2015._
- [ ] **Software Testing / V&V (VI.H) — system level (both levels)** — summary of unit, integration, and system testing; complete system-level test protocol with per-case expected/observed results and pass/fail; and system-level test report. _Cite: June 14, 2023 guidance (media/153781), Section VI.H._
- [ ] **Software Testing / V&V (VI.H) — unit and integration level (Enhanced only)** — full unit-level and integration-level test protocols with per-case expected/observed results and pass/fail, plus reports. _Not required for Basic-level devices._ _Cite: June 14, 2023 guidance (media/153781), Section VI.H._
- [ ] **Software Version History (VI.I)** — table with date, version number, and change description for each version under design controls; last entry is the final release version with a difference assessment versus the tested version. _Cite: June 14, 2023 guidance (media/153781), Section VI.I._
- [ ] **Unresolved Anomalies (VI.J)** — table of known unresolved defects with description, discovery method, root cause, safety/effectiveness impact, evaluation outcome, and risk-based rationale for release without correction. _Cite: June 14, 2023 guidance (media/153781), Section VI.J; ANSI/AAMI SW91._

---

*End of `02-software-documentation.md`*
