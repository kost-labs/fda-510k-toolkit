# Device Profile Guide

**Purpose:** Explains how to research and populate every field in `templates/device-profile.md` so that the resulting profile accurately characterises a device for downstream 510(k) gap analysis.

> Written against FDA guidance current as of 2026-06. Verify currency and any FDA consensus-standard recognition numbers against live FDA sources before relying on them.

---

## House Style for Reference Files

This file establishes the conventions that all reference files in this skill follow:

- **Currency line:** Every reference file opens with the `> Written against…` block above.
- **Live-verification notes:** Where a regulation number, recognition number, or guidance version matters for compliance, the text instructs live verification rather than asserting a number that may drift.
- **No product names:** All examples are generic. No manufacturer, product, or company names appear in any reference file.
- **Citations:** Regulatory claims cite the primary source (CFR, statute, FDA guidance URL or docket number) inline.
- **Forward slashes only:** File paths use `/`, never backslashes.
- **File length:** Reference files target 300–600 lines; extract large tables to separate appendix files.

---

## Table of Contents

1. [Intended Use vs Indications for Use](#1-intended-use-vs-indications-for-use)
2. [Device Class and Product Code](#2-device-class-and-product-code)
3. [510(k) Type](#3-510k-type)
4. [Documentation Level: Basic vs Enhanced](#4-documentation-level-basic-vs-enhanced)
5. [IEC 62304 Software Safety Class](#5-iec-62304-software-safety-class)
6. [Cyber-Device Test](#6-cyber-device-test)
7. [AI/ML In-Scope Determination](#7-aiml-in-scope-determination)
8. [Output Instruction](#8-output-instruction)

---

## 1. Intended Use vs Indications for Use

### Definitions

**Intended use** is the general purpose or function for which a device is made. Under 21 CFR 801.4, intended use is determined by the objective intent of the person legally responsible for the labeling—typically evidenced by labeling claims, advertising, and the circumstances of the device's distribution.

**Indications for use** are the disease, condition, purpose, or patient population for which the device is intended. They appear on FDA Form 3881 and provide the clinical specificity within the broader intended use statement.

### Why the distinction matters for 510(k)

Substantial equivalence requires the same intended use as the predicate (21 USC 360c(i)(1)). A change in indications for use creates a **new intended use only when the change affects the safety or effectiveness** of the device as compared to the predicate. If the changed indication does not raise new safety or effectiveness questions, substantial equivalence may still be demonstrable.

- Indications that merely narrow or subset the predicate's population (e.g., restricting to adult patients when the predicate was all ages) generally do not create a new intended use.
- Indications that expand scope—adding a new anatomic region, a new clinical decision, or a new disease class—typically do create a new intended use and require fresh SE analysis.

### Profile action

1. Draft the intended use statement in one or two sentences using objective, non-promotional language.
2. Draft the indications for use statement at the level of clinical specificity required by Form 3881.
3. Compare both against the selected predicate's cleared labeling (accessible via FDA 510(k) database).
4. Flag any mismatch for SE analysis.

---

## 2. Device Class and Product Code

### FDA device classification overview

Every device is assigned to one of three regulatory classes (I, II, III) under 21 CFR Chapter I, Subchapter H, based on the level of control necessary to provide reasonable assurance of safety and effectiveness:

| Class | Level of control | Pathway |
|-------|-----------------|---------|
| I | General controls | Usually exempt; some 510(k) |
| II | General + special controls | 510(k) (unless exempt) |
| III | General controls + PMA | PMA (or De Novo → 510(k)) |

### Finding the device's classification and product code

Use the **FDA Product Classification Database**:

- **Browse by regulation number:** `https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm?RegulationNumber=<n>&start_search=1`
  Replace `<n>` with the CFR part and section (e.g., `892.2050`).
- **Look up a known product code directly:** `https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm?id=<CODE>`
  Replace `<CODE>` with the three-letter code (e.g., `LLZ`).
- **Keyword search:** Use the "Classification Name" field for plain-language terms.

Each record shows: regulation number, classification name, device class, 510(k)/PMA/exempt status, reviewing office, and any special controls.

### Worked example: imaging post-processing software (neutral illustration)

**21 CFR 892.2050** — "Medical image management and processing system" — illustrates how classification and product codes work for a software-only device.

- **Class:** II
- **Regulatory pathway:** 510(k) required (not exempt)
- **Special controls:** Voluntary consensus standards — DICOM, JPEG, and SMPTE Test Pattern (as referenced in the regulation)
- **Reviewing office:** Office of Radiological Health (CDRH)
- **Identification scope (from the regulation):** Covers "advanced or complex image processing," image segmentation, multi-modality image registration, 3D visualization, and semi-automated or time-series measurements.

**Representative product codes under 892.2050:**

| Code | Name | Key scope note |
|------|------|----------------|
| LLZ | System, image processing, radiological | Classic radiological image-processing systems (PACS-type) |
| QIH | Automated radiological image processing software | Software implementing AI including **nonadaptive** machine learning; adaptive AI algorithms are **explicitly excluded** from QIH scope |

> **Live verification required:** Product code scopes and special controls can be updated by FDA classification orders. Always confirm the current record in the Product Classification Database before relying on a code assignment.

**Adjacent codes that may apply to AI-diagnostic functions** (own special controls, not under 892.2050):
- 892.2080 (QFM): Computer-aided triage/notification
- 892.2090 (QDQ, QBS): Computer-aided detection/diagnosis

**Exempt code to distinguish (not a processing code):**
- LMB under 892.2010: Image storage device — Class I, 510(k)-exempt. Do not conflate with processing codes.

### Profile action

1. Identify the CFR regulation number that most precisely covers the device's function.
2. Confirm the product code using the database URL patterns above.
3. Record class, special controls, and reviewing office in the profile.
4. If the device spans multiple product codes (e.g., a combined storage and processing function), document each and identify the primary submission code.

---

## 3. 510(k) Type

FDA offers three 510(k) submission types. Select based on the nature of the device and the submission strategy.

### Traditional 510(k)

- **Default pathway** when no special condition applies.
- Demonstrates substantial equivalence to a predicate through descriptive information, performance testing, and an SE comparison (21 CFR 807.87).
- Most imaging software submissions use Traditional 510(k).

### Special 510(k)

- Available **only when the submission is for a modification to the submitter's own legally marketed device** — the same company that cleared the original device.
- Modification must **not** change the device's intended use and must **not** alter its fundamental scientific technology.
- Relies on design controls (21 CFR 820.30 / QMSR) as the primary evidence of equivalence; full performance data typically not required unless the change raises new safety/effectiveness questions.
- Guidance: "The Special 510(k) Program" (FDA, September 13, 2019).

### Abbreviated 510(k)

- Relies on one or more of the following: FDA guidance documents, special controls, or FDA-recognized consensus standards.
- Submitter provides a **Declaration of Conformity** to the relevant standard or guidance in lieu of some or all performance testing.
- Appropriate when a recognized standard fully characterizes the performance of the device.
- Guidance: "The Abbreviated 510(k) Program" (FDA, September 13, 2019).

### Decision criteria

| Condition | Type |
|-----------|------|
| New device or new company to the cleared device | Traditional |
| Own-device modification, no intended-use or fundamental tech change | Special |
| Recognized standard covers the device fully and submitter can declare conformity | Abbreviated |
| Combination of recognized standard + remaining elements | Abbreviated (partial DoC) or Traditional |

> Reference: 21 CFR Part 807 Subpart E; FDA 510(k) Submission Programs page at `fda.gov/medical-devices/premarket-notification-510k/510k-submission-programs`.

---

## 4. Documentation Level: Basic vs Enhanced

### Source

FDA guidance: "Content of Premarket Submissions for Device Software Functions," issued June 14, 2023 (Docket FDA-2021-D-0775; CDRH GUI00000337). This guidance superseded the May 2005 software guidance; the transition ended August 14, 2023. eSTAR v4 uses the 2023 Documentation Level model.

### The two levels

| Level | Trigger |
|-------|---------|
| **Enhanced** | Any submission that includes a device software function where a failure or flaw **could present a hazardous situation** with a **probable risk of death or serious injury** to the patient, user, or others, assessed **pre-mitigation** (before risk controls are applied) |
| **Basic** | Everything else — failure or flaw does not meet the Enhanced threshold |

### Key interpretive points

- **Pre-mitigation assessment:** The classification is based on potential harm before considering risk controls. A device that achieves safe residual risk through mitigation is still Enhanced if unmitigated risk could cause probable death or serious injury.
- **"Probable" scope:** Excludes purely hypothetical risks (see footnote 29 of the guidance). A plausible failure pathway leading to serious harm qualifies; a purely speculative or astronomically improbable chain does not.
- **"Serious injury"** is defined per 21 CFR 803.3(w).
- **Whole-device context:** Assess based on the risks of the device as a whole in the context of its intended use, not solely an isolated software module.
- **All foreseeable hazards** must be considered, including reasonably foreseeable misuse and the likelihood of cybersecurity compromise.

### Always-Enhanced categories (no rebuttal available)

- Blood donation transfusion-transmitted infection (TTI) testing software
- Donor and recipient compatibility software
- Automated blood cell separator software (transfusion or manufacturing)
- Blood Establishment Computer Software (BECS)

### Generally-Enhanced categories (rebuttable with rationale)

- Combination-product device constituent parts (21 CFR 3.2(e))
- **Class III devices** — Class III devices are likely Enhanced, but this is not automatic; a submitter may provide reasoned rationale that the Class III device's software does not meet the Enhanced threshold

### Class relationship

Documentation Level is **not** synonymous with device class:
- Class II devices can be Basic or Enhanced depending on the software risk assessment.
- Class III devices are generally (but not automatically) Enhanced.

### Documentation Level vs IEC 62304 safety class

These are assessed independently using different criteria:
- Documentation Level is assessed pre-mitigation against the probable-harm threshold.
- IEC 62304 safety class (see Section 5) is assessed based on the risk of harm from software failure considering allowable external risk controls (post-AMD1:2015).
- As a rough correlation (not a rule): IEC 62304 Class A/B roughly aligns with Basic; Class C roughly aligns with Enhanced — but FDA explicitly requires independent assessment.

### Profile action

1. Identify all device software functions.
2. For each, assess whether an unmitigated failure or flaw could present a hazardous situation with a probable risk of death or serious injury.
3. If any function meets the Enhanced threshold, the submission is Enhanced overall.
4. Check whether the device falls into an always-Enhanced or generally-Enhanced category.
5. Record the level and the rationale in the profile.

---

## 5. IEC 62304 Software Safety Class

### Standard

IEC 62304:2006 + AMD1:2015 (consolidated). FDA-recognized consensus standard — **verify the current recognition number and recognized edition** at the FDA Recognized Consensus Standards Database (`accessdata.fda.gov/scripts/cdrh/cfdocs/cfstandards/search.cfm`) before citing in a submission.

### Safety classes (clause 4.3)

| Class | Definition |
|-------|-----------|
| **A** | No injury or damage to health is possible as a result of the software item failure |
| **B** | Non-serious injury is the maximum credible result of software item failure |
| **C** | Death or serious injury is a possible result of software item failure |

### AMD1:2015 change: risk-of-harm basis

AMD1:2015 changed the classification basis from **severity alone** to **risk of harm**. This allows **external risk controls** — hardware safeguards or procedural controls outside the software — to lower the assigned safety class. A software item that could cause serious harm in isolation may be classified as Class B or A if robust external controls reliably prevent that harm pathway from reaching the patient.

- The standard retains the assumption that software failure will occur (100% probability of software-level failure is assumed for class determination).
- The focus shifts to whether a software failure can reach the patient as harm given the full system context.
- AMD1 also made **system testing** (clause 5.7) mandatory for Class A (previously it was optional for Class A).

### Development process obligations by class (clause 5)

| Activity | Class A | Class B | Class C |
|----------|---------|---------|---------|
| Software Development Plan (5.1) | Required | Required | Required |
| Software Requirements Specification (5.2) | Required | Required | Required |
| Software Architecture (5.3) | Not required | Required | Required |
| Detailed Design / SDS (5.4) | Not required | Partial | Full |
| Unit verification (documented) (5.5) | Not required | Required | Required |
| Integration testing (5.6) | Not required | Required | Required |
| System testing (5.7) | Required (AMD1) | Required | Required |
| Release documentation (5.8) | Required | Required | Required |

> **Note:** Software unit implementation (IEC 62304 §5.5.1) applies to all classes including Class A; only the documented unit-level verification records are required for Class B and C.

Supporting processes (clauses 6–9: maintenance, risk management, configuration management, problem resolution) apply to all classes but scale in rigor with the safety class.

### SOUP obligations

Software of Unknown Provenance (SOUP) — third-party libraries, open-source components, operating systems — must be tracked in a SOUP list (clause 8.1.2: title, manufacturer, version for all classes). For Class B and C, functional and performance requirements, required hardware/software environment, and known published anomaly lists must also be documented (clauses 5.3.3, 5.3.4, 7.1.2–7.1.3).

### Relationship to the Documentation Level

A Declaration of Conformity to FDA-recognized IEC 62304 (citing specific subclauses: 5.1.1–5.1.3, 5.1.6–5.1.9, clause 6, clause 8 for Basic; subclause 5.1, clause 6, clause 8 for Enhanced) may be used in lieu of narrative development, configuration management, and maintenance documentation per the June 2023 FDA software guidance (element VI.G).

### Profile action

1. Identify software items (the software system and any separately identifiable units with distinct failure modes).
2. For each item, assess whether a failure could cause: (a) no harm, (b) non-serious injury, or (c) death or serious injury — considering external risk controls (AMD1:2015 basis).
3. Assign the most restrictive class that applies.
4. Record class per item (or per system if treated as a single item) and the rationale.

---

## 6. Cyber-Device Test

### Statutory basis

Section 524B of the FD&C Act (21 USC 360n-2), added by Section 3305 of the Consolidated Appropriations Act, 2023 (Pub. L. 117-328, signed December 29, 2022), effective March 29, 2023. Applies to 510(k), PMA, De Novo, PDP, and HDE submissions.

RTA enforcement for cybersecurity information began October 1, 2023 (grace period from March 29, 2023).

### The three-prong conjunctive test (524B(c))

A device is a **"cyber device"** — and therefore subject to the full 524B(b) cybersecurity requirements — only if it meets **all three prongs**:

| Prong | Requirement |
|-------|------------|
| 1. Software | Includes software validated, installed, or authorized by the sponsor |
| 2. Internet connectivity | Has the ability to connect to the internet |
| 3. Vulnerability | Has technological characteristics that could be vulnerable to cybersecurity threats |

The test is conjunctive: all three must be satisfied. A device that contains software but cannot connect to the internet is not a cyber device under 524B(c) (though it may still carry cybersecurity obligations under the general premarket cybersecurity guidance if it has any network or data interface risk).

### 524B(b) requirements for cyber devices

If the device is a cyber device, the submission must include:

1. **(b)(1)** A plan to monitor, identify, and address post-market cybersecurity vulnerabilities, including a coordinated vulnerability disclosure (CVD) process.
2. **(b)(2)** Processes to design, develop, and maintain the device with reasonable cybersecurity assurance, including:
   - Providing updates and patches on a **regular, reasonably-justified cycle** for known unacceptable vulnerabilities
   - Providing updates and patches **as soon as possible out-of-cycle** for critical vulnerabilities creating uncontrolled risk
3. **(b)(3)** A Software Bill of Materials (SBOM) covering commercial, open-source, and off-the-shelf software components.
4. **(b)(4)** Other requirements as FDA may specify by regulation.

### Broader cybersecurity obligations

Even for non-cyber-devices, FDA's premarket cybersecurity guidance ("Cybersecurity in Medical Devices: Quality System Considerations and Content of Premarket Submissions," final September 27, 2023; updated June 27, 2025 (a later revision may exist — confirm the current version and date live at fda.gov before citing)) applies to any device that contains software and presents cybersecurity risk. Verify the current version at `fda.gov`.

### Profile action

1. Confirm whether the device includes software (prong 1) — virtually certain for any software-only device.
2. Confirm whether it can connect to the internet — any device with a network interface, cloud connection, or web-based component qualifies.
3. Assess whether it has characteristics that could be exploited by a cyber threat — a networked device with any data interface almost always satisfies this.
4. Record the cyber-device determination (yes/no) and the rationale for each prong.
5. If yes: flag that 524B(b) requirements (CVD plan, SBOM, patch management, security design) must be addressed in the submission.

---

## 7. AI/ML In-Scope Determination

### SaMD vs SiMD

**Software as a Medical Device (SaMD):** Software intended to be used for one or more medical purposes that performs those purposes **without** being part of a hardware medical device (IMDRF N10:2013 definition).

**Software in a Medical Device (SiMD):** Software that **drives or controls** a hardware medical device — e.g., embedded firmware controlling an infusion pump, or software controlling a laser system. SiMD is not SaMD.

FDA's umbrella regulatory term is **"device software functions."** The SaMD/SiMD distinction affects the clinical evaluation framework (IMDRF N12 risk categorization applies to SaMD) but both are subject to 510(k) and the June 2023 software guidance.

### Is the ML function part of the device claim?

Not all AI/ML present in a device is subject to AI/ML-specific regulatory obligations. The critical question is: **is the ML function part of the device's medical purpose claim?**

| Scenario | Regulatory treatment |
|----------|---------------------|
| ML directly produces a clinical output (diagnosis, detection, treatment recommendation) that appears in labeling | In scope — full AI/ML documentation required |
| ML performs a supporting function (e.g., image pre-processing, quality filtering, fallback classification) whose output is an input to a deterministic primary path — and this supporting function is **not** itself a labeled clinical claim | May be treated proportionately — algorithm description, training/test data, performance validation, and failure-mode handling required; full PCCP likely not needed unless continuous learning is planned |
| ML used solely for internal engineering (e.g., automated test generation, build tooling) and not part of the device | Not subject to device AI/ML requirements |

### Adaptive vs nonadaptive ML

This distinction directly affects product code eligibility (see Section 2, QIH code):

- **Nonadaptive (static/locked) ML:** The model parameters are fixed at the time of submission and do not change post-deployment. Outputs are deterministic for a given input. Standard 510(k) submission covers the device as cleared.
- **Adaptive ML:** The model updates its parameters based on new data during deployment. Requires a Predetermined Change Control Plan (PCCP) if pre-authorized modifications are sought under FD&C Act §515C (21 U.S.C. 360e-4), added by FDORA §3308; otherwise, each update that meets the definition of a modification may require a new submission.

> **PCCP guidance:** "Marketing Submission Recommendations for a Predetermined Change Control Plan for AI-Enabled Device Software Functions," final December 2024 (FR December 4, 2024); statutory basis: FD&C Act §515C (21 U.S.C. 360e-4), added by FDORA §3308.

> **AI lifecycle guidance:** "Artificial Intelligence-Enabled Device Software Functions: Lifecycle Management and Marketing Submission Recommendations," draft January 2025. Verify current status at `fda.gov`.

### Good Machine Learning Practice (GMLP)

FDA, Health Canada, and MHRA jointly published GMLP Guiding Principles (October 27, 2021), 10 non-binding principles covering: multidisciplinary expertise, software engineering and security, representative data, train/test independence, reference datasets, model design, human-AI team performance, clinically relevant testing, user information, and deployment monitoring. IMDRF N88:2025 covers GMLP in the international framework.

For a supporting, non-diagnostic ML function (e.g., a nonadaptive classifier behind a deterministic primary path), proportionate GMLP application focuses on: representative test data across relevant strata, train/test independence, documented performance metrics (accuracy, precision, recall, confusion matrix), failure-mode handling, and lightweight misclassification monitoring post-deployment.

### Profile action

1. List all ML/AI components in the device.
2. For each: determine whether it is SaMD or SiMD; determine whether it is part of the device's medical purpose claim in labeling.
3. Determine whether each component uses adaptive or nonadaptive ML.
4. Record: in-scope determination, SaMD/SiMD, adaptive/nonadaptive, and whether a PCCP is planned.
5. Flag adaptive ML for PCCP analysis in the gap checklist.

---

## 8. Output Instruction

Once all profile fields have been researched and populated, write the completed device profile to:

```
<target>/regulatory/device-profile.md
```

Use `templates/device-profile.md` as the starting template. Complete every field; do not leave placeholder text in the output file. Fields that genuinely do not apply (e.g., cyber-device prongs for a non-networked device) should be answered with a brief "N/A — [reason]" rather than left blank.

The completed profile is the primary input to downstream gap-analysis reference files (e.g., software documentation checklist, cybersecurity checklist, labeling checklist). Accuracy here determines the relevance of every downstream checklist item.

---

*End of `00-device-profile-guide.md`*
