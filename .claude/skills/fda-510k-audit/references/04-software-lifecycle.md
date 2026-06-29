# Software Lifecycle

**Purpose:** Describes the IEC 62304 software lifecycle process requirements as applied to device software submissions, including the per-class artifact obligations, SOUP list requirements, and a checklist of required submission artifacts.

> Written against FDA guidance current as of 2026-06. Verify currency and any FDA consensus-standard recognition numbers against live FDA sources before relying on them.

---

## Table of Contents

1. [Governing Standard](#1-governing-standard)
2. [Software Safety Classes](#2-software-safety-classes)
3. [Software Development Process — Clause 5 Obligations by Class](#3-software-development-process--clause-5-obligations-by-class)
4. [Per-Class Artifact Table](#4-per-class-artifact-table)
5. [Supporting Processes — Clauses 6–9](#5-supporting-processes--clauses-6-9)
6. [SOUP Requirements](#6-soup-requirements)
7. [Declaration of Conformity Option](#7-declaration-of-conformity-option)
8. [Required artifacts](#8-required-artifacts)

---

## 1. Governing Standard

**IEC 62304:2006+AMD1:2015** (consolidated edition). This is an FDA-recognized consensus standard.

> **Critical:** Do NOT cite a recognition number in a submission without first verifying it at the FDA Recognized Consensus Standards Database (`accessdata.fda.gov/scripts/cdrh/cfdocs/cfstandards/search.cfm`). Recognition numbers for IEC 62304 editions can change. Verify the current number and the exact recognized edition before citing in any submission or Declaration of Conformity.

The standard defines the lifecycle requirements for software in medical devices and for software that is a medical device. FDA's June 2023 software guidance ("Content of Premarket Submissions for Device Software Functions," media/153781) allows a Declaration of Conformity (DoC) to FDA-recognized IEC 62304 in lieu of certain narrative documentation elements (see Section 7).

---

## 2. Software Safety Classes

IEC 62304 clause 4.3 assigns each software item to one of three safety classes based on the risk of harm from software failure.

| Class | Definition |
|-------|-----------|
| **A** | No injury or damage to health is possible as a result of the software item failure |
| **B** | Non-serious injury is the maximum credible result of software item failure |
| **C** | Death or serious injury is a possible result of software item failure |

### AMD1:2015 Change: Risk of Harm Basis

Before AMD1:2015, the classification basis was **severity alone**. AMD1:2015 changed the basis to **risk of harm**, which allows **external risk controls** — hardware safeguards or procedural controls outside the software — to lower the assigned safety class. A software item that could cause serious harm in isolation may be classified as Class B or A if robust, reliable external controls prevent that harm pathway from reaching the patient.

Key AMD1:2015 principles:
- The standard retains the assumption that software failure **will** occur (100% software failure probability assumed for class determination; the probability of the software defect itself is not estimated).
- The focus is on whether a software failure can **reach the patient as harm** given the full system context.
- AMD1:2015 also made **system testing** (clause 5.7) **mandatory for Class A** (previously optional for Class A).

### Relationship to Documentation Level

IEC 62304 safety class and FDA Documentation Level (Basic/Enhanced) are assessed independently using different criteria:
- Safety class: based on risk of harm considering allowable external controls (post-AMD1:2015).
- Documentation Level: assessed pre-mitigation against the probable death or serious injury threshold.
- As a rough correlation (not a regulatory rule): Class A/B roughly aligns with Basic; Class C roughly aligns with Enhanced. FDA requires independent assessment.

---

## 3. Software Development Process — Clause 5 Obligations by Class

Clause 5 of IEC 62304 defines the software development lifecycle activities. Required activities scale with the assigned safety class.

### 5.1 — Software Development Planning

**All classes (A, B, C).** Produce a Software Development Plan documenting: lifecycle model, deliverables, standards, tools, integration/system test planning, and configuration management approach.

### 5.2 — Software Requirements Analysis

**All classes (A, B, C).** Produce a Software Requirements Specification (SRS) documenting functional, performance, interface, and safety requirements. Safety requirements include risk control measures from the ISO 14971 risk management process.

### 5.3 — Software Architectural Design

**Classes B and C only (not required for Class A).** Document the software architecture showing the decomposition into software items, their interfaces, and their relationships. For Class B and C, the architecture document must also identify SOUP components (see Section 6 for SOUP obligations).

### 5.4 — Software Detailed Design

**Class C only (full).** Class B requires identification of software units (clause 5.4.1) but not the full detailed design. Class C requires:
- Complete detailed design for each software unit (5.4.2)
- Verification that the detailed design implements the architectural design (5.4.3)
- Detailed design is used to produce the Software Design Specification (SDS) submitted to FDA for Enhanced-level devices.

### 5.5 — Software Unit Implementation and Verification

**Implementation (5.5.1): All classes.** All software units must be implemented.

**Documented verification (5.5.2–5.5.5): Classes B and C.** For Class A, documented unit-level verification records are not required (though implementation still occurs). For Class B and C, unit verification must be documented with per-unit pass/fail evidence.

### 5.6 — Software Integration and Integration Testing

**Classes B and C only.** An Integration Test Plan and Integration Test Reports must be produced. Class A does not require formal software integration testing records.

### 5.7 — Software System Testing

**All classes (A, B, C) — AMD1:2015 change.** System testing is mandatory for all classes following AMD1:2015. System Test Plan and System Test Reports must be produced for all classes.

### 5.8 — Software Release

**All classes (A, B, C).** Release documentation must be produced, including confirmation that all planned activities have been completed and a list of known anomalies (open defects) remaining at release.

---

## 4. Per-Class Artifact Table

The following table summarizes the clause 5 artifacts required for each safety class. Supporting process artifacts (clauses 6–9) are addressed separately in Section 5.

| Activity / Artifact | Clause | Class A | Class B | Class C |
|---------------------|--------|---------|---------|---------|
| Software Development Plan | 5.1 | Required | Required | Required |
| Software Requirements Specification (SRS) | 5.2 | Required | Required | Required |
| Software Architecture Document | 5.3 | Not required | Required | Required |
| SOUP identification in architecture | 5.3.3 | Not required | Required | Required |
| Software unit identification | 5.4.1 | Not required | Required | Required |
| Full detailed design / SDS | 5.4.2–5.4.4 | Not required | Not required | Required |
| Software unit implementation | 5.5.1 | Required | Required | Required |
| Documented unit verification records | 5.5.2–5.5.5 | Not required | Required | Required |
| Integration Test Plan and Reports | 5.6 | Not required | Required | Required |
| System Test Plan and Reports | 5.7 | Required (AMD1) | Required | Required |
| Release documentation + anomaly list | 5.8 | Required | Required | Required |

> **Note on Class A system testing:** AMD1:2015 made clause 5.7 mandatory for Class A. Submissions based on pre-AMD1 conformity (i.e., citing the 2006 edition without AMD1) do not carry this obligation, but FDA recognition numbers reflect the AMD1:2015 consolidated edition — verify the recognized edition live.

---

## 5. Supporting Processes — Clauses 6–9

The supporting processes apply to **all safety classes** but scale in rigor and documentation completeness with the class.

| Process | Clause | Summary |
|---------|--------|---------|
| **Software Maintenance** | 6 | Maintenance plan; change management; re-entry into the development lifecycle for changes. |
| **Software Risk Management** | 7 | Software-specific risk management building on ISO 14971; includes SOUP failure mode analysis and published anomaly review for Class B and C. |
| **Software Configuration Management** | 8 | Configuration identification, change control, and SOUP tracking (SOUP list: clause 8.1.2 for all classes). |
| **Software Problem Resolution** | 9 | Problem identification, analysis, and resolution process; maps to CAPA in the quality system. |

---

## 6. SOUP Requirements

**SOUP (Software of Unknown Provenance):** Third-party libraries, open-source software components, operating systems, databases, commercial off-the-shelf software, and any software for which adequate software development records are not available to demonstrate conformity to the standard.

### SOUP Tracking Obligations by Class

| Obligation | Clause | Class A | Class B | Class C |
|------------|--------|---------|---------|---------|
| SOUP list: title, manufacturer/supplier, version identifier | 8.1.2 | Required | Required | Required |
| SOUP functional and performance requirements documented | 5.3.3 | Not required | Required | Required |
| SOUP required hardware and software environment documented | 5.3.4 | Not required | Required | Required |
| Architecture shows how SOUP is integrated (clause 5.3.6(c)) | 5.3.6(c) | Not required | Required | Required |
| SOUP failure modes analyzed and incorporated into risk mgmt | 7.1.2(c) | Not required | Required | Required |
| Published anomaly lists reviewed; impact on safety documented | 7.1.3 | Not required | Required | Required |

### SOUP List Minimum Content (All Classes, Clause 8.1.2)

For every SOUP component, the list must record:
1. Title (name of the software item)
2. Manufacturer / supplier name
3. Version identifier (or unique version descriptor)

For Class B and C, the list is augmented with the additional requirements in clauses 5.3.3, 5.3.4, 7.1.2(c), and 7.1.3.

### SOUP and Cybersecurity

SOUP components are also inputs to the Software Bill of Materials (SBOM) required for cyber devices under FD&C Act §524B(b)(3). The IEC 62304 SOUP list and the SBOM serve different but overlapping purposes — the SOUP list is a lifecycle/risk document; the SBOM is a security transparency artifact. Both must be maintained and reconciled. See `05-cybersecurity.md` for SBOM requirements.

---

## 7. Declaration of Conformity Option

Under the June 2023 FDA software guidance (element VI.G), a submitter may substitute narrative development, configuration management, and maintenance documentation with a Declaration of Conformity to FDA-recognized IEC 62304.

| Documentation Level | Applicable IEC 62304 Subclauses for DoC |
|---------------------|----------------------------------------|
| **Basic** | Subclauses 5.1.1–5.1.3, 5.1.6–5.1.9; Clause 6 (maintenance); Clause 8 (configuration management) |
| **Enhanced** | Subclause 5.1 (complete); Clause 6; Clause 8 |

> **DoC citation requirement:** The DoC must cite the specific FDA recognition number for the IEC 62304 edition being declared against. **Verify the current recognition number live** at the FDA Recognized Consensus Standards Database before drafting the DoC. Do not use a recognition number from secondary sources or older submissions without confirming it remains current.

The DoC does not substitute for test records (VI.H), risk management records (VI.C), or other elements — only for the VI.G narrative development practices documentation.

---

## 8. Required artifacts

> The audit uses this checklist to verify that the software lifecycle documentation is complete and appropriately scaled to the assigned IEC 62304 safety class. Items carry the primary citation.

- [ ] **Software safety class assigned (A, B, or C) with rationale** — each software item (or system if treated as a single item) assigned a class under IEC 62304 clause 4.3; rationale addresses AMD1:2015 external-risk-control basis. _Cite: IEC 62304:2006+AMD1:2015, Clause 4.3 (verify current recognition number live)._
- [ ] **Software Development Plan (5.1, all classes)** — documents lifecycle model, deliverables, milestones, tools, standards, and configuration management approach. _Cite: IEC 62304:2006+AMD1:2015, Clause 5.1._
- [ ] **Software Requirements Specification / SRS (5.2, all classes)** — functional, performance, interface, and safety requirements; safety requirements traceable to risk controls in the RMF. _Cite: IEC 62304:2006+AMD1:2015, Clause 5.2._
- [ ] **Software Architecture Document (5.3, Class B and C only)** — decomposition into software items, interfaces, relationships; SOUP components identified within the architecture. _Not required for Class A._ _Cite: IEC 62304:2006+AMD1:2015, Clauses 5.3._
- [ ] **Full Detailed Design / SDS (5.4, Class C only)** — complete design for each software unit, verifying implementation of the architectural design. _Not required for Class A or B._ _Cite: IEC 62304:2006+AMD1:2015, Clauses 5.4.2–5.4.4._
- [ ] **Documented unit verification records (5.5, Class B and C only)** — per-unit pass/fail evidence; complete for all software units. _Not required for Class A._ _Cite: IEC 62304:2006+AMD1:2015, Clauses 5.5.2–5.5.5._
- [ ] **Integration Test Plan and Reports (5.6, Class B and C only)** — integration test plan with per-case expected/observed results and pass/fail; integration test report. _Not required for Class A._ _Cite: IEC 62304:2006+AMD1:2015, Clause 5.6._
- [ ] **System Test Plan and Reports (5.7, all classes — AMD1:2015 mandatory)** — system-level test protocol with per-case expected/observed results and pass/fail; system test report. _Required for Class A following AMD1:2015._ _Cite: IEC 62304:2006+AMD1:2015, Clause 5.7._
- [ ] **Release documentation and known anomaly list (5.8, all classes)** — release confirmation that all planned activities are complete; list of known open anomalies at release. _Cite: IEC 62304:2006+AMD1:2015, Clause 5.8._
- [ ] **SOUP list — minimum content (8.1.2, all classes)** — for every SOUP component: title, manufacturer/supplier, and version identifier. _Cite: IEC 62304:2006+AMD1:2015, Clause 8.1.2._
- [ ] **SOUP functional and performance requirements (5.3.3, Class B and C only)** — documented functional and performance requirements for each SOUP item to allow evaluation of adequacy. _Not required for Class A._ _Cite: IEC 62304:2006+AMD1:2015, Clause 5.3.3._
- [ ] **SOUP hardware and software environment (5.3.4, Class B and C only)** — documented required hardware and software environment for each SOUP item. _Not required for Class A._ _Cite: IEC 62304:2006+AMD1:2015, Clause 5.3.4._
- [ ] **SOUP failure mode analysis in risk management (7.1.2(c), Class B and C only)** — known SOUP failure modes incorporated into the software risk management process and ISO 14971 RMF. _Not required for Class A._ _Cite: IEC 62304:2006+AMD1:2015, Clause 7.1.2(c)._
- [ ] **SOUP published anomaly list review (7.1.3, Class B and C only)** — published anomaly lists for each SOUP component reviewed; safety impact of any relevant anomalies documented. _Not required for Class A._ _Cite: IEC 62304:2006+AMD1:2015, Clause 7.1.3._
- [ ] **Maintenance process documentation (Clause 6, all classes)** — maintenance plan covering change management and re-entry into the development lifecycle for changes; OR included in the Declaration of Conformity to IEC 62304. _Cite: IEC 62304:2006+AMD1:2015, Clause 6._
- [ ] **Configuration management documentation (Clause 8, all classes)** — configuration identification, change control, and SOUP tracking; OR included in the Declaration of Conformity to IEC 62304. _Cite: IEC 62304:2006+AMD1:2015, Clause 8._
- [ ] **Problem resolution process (Clause 9, all classes)** — problem identification, analysis, resolution, and escalation process aligned with quality system CAPA. _Cite: IEC 62304:2006+AMD1:2015, Clause 9._

---

*End of `04-software-lifecycle.md`*
