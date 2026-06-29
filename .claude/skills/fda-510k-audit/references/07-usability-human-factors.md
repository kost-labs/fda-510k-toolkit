# Usability and Human Factors Engineering

**Purpose:** Describes the IEC 62366-1 usability engineering process as applied to device software submissions, defines the use-related risk analysis (URRA) and critical-task framework, identifies the FDA Human Factors Content guidance categories, and provides a checklist of required artifacts.

> Written against FDA guidance current as of 2026-06. Verify currency and any FDA consensus-standard recognition numbers against live FDA sources before relying on them.

---

## Table of Contents

1. [Governing Standards and Guidance](#1-governing-standards-and-guidance)
2. [Usability Engineering Process Overview](#2-usability-engineering-process-overview)
3. [Use Specification](#3-use-specification)
4. [Use-Related Risk Analysis (URRA)](#4-use-related-risk-analysis-urra)
5. [Critical Task Identification](#5-critical-task-identification)
6. [UI Specification](#6-ui-specification)
7. [Formative Evaluation](#7-formative-evaluation)
8. [Summative (Validation) Evaluation](#8-summative-validation-evaluation)
9. [Usability Engineering File (UEF)](#9-usability-engineering-file-uef)
10. [FDA HF Content Guidance — Categories 1, 2, and 3](#10-fda-hf-content-guidance--categories-1-2-and-3)
11. [Integration with Risk Management](#11-integration-with-risk-management)
12. [Proportionality Considerations](#12-proportionality-considerations)
13. [Required artifacts](#13-required-artifacts)

---

## 1. Governing Standards and Guidance

| Source | Status |
|--------|--------|
| **IEC 62366-1:2015 + AMD1:2020** (consolidated Ed 1.1) | US designation: ANSI/AAMI/IEC 62366-1:2015/(R)2021+AMD1:2020. FDA-recognized consensus standard — **verify the current recognition number and recognized edition** at the FDA Recognized Consensus Standards Database before citing in a submission. |
| **IEC/TR 62366-2:2016** | Companion technical report providing guidance on the application of IEC 62366-1. Not a standard for conformity; used for interpretive guidance only. |
| **FDA "Applying Human Factors and Usability Engineering to Medical Devices"** | Final guidance, February 3, 2016. Primary FDA guidance on conducting and documenting HFE/UE for medical devices. |
| **FDA "Content of Human Factors Information in Medical Device Marketing Submissions"** | Draft December 9, 2022; **final May 29, 2026; effective August 1, 2026**. Governs what HFE/UE information must be submitted in marketing submissions (510(k), PMA, De Novo). Verify currency and effective date at `fda.gov`. |

> **Note:** The Content of Human Factors Information guidance finalized on May 29, 2026, with an effective date of August 1, 2026. Submissions filed on or after August 1, 2026, must conform to the final guidance. Verify the current version and effective-date enforcement policy live before relying on this date.

---

## 2. Usability Engineering Process Overview

IEC 62366-1 defines a **Usability Engineering Process** intended to analyze, specify, develop, and evaluate the usability of a medical device's user interface (UI) with respect to safety. The process is not linear — it supports iterative development — but the key outputs must be established in sequence:

```
Use Specification
  → Identify UI characteristics related to safety & use errors
    → Identify hazards and hazardous situations from use errors
      → Identify hazard-related use scenarios (URRA)
        → Select hazard-related use scenarios for summative evaluation
          → UI Specification
            → UI Evaluation Plan
              → Formative Evaluation(s) [iterative]
                → Summative Evaluation (if critical tasks exist)
                  → Usability Engineering File
```

The **Usability Engineering File (UEF)** is the master output that compiles all usability engineering records.

---

## 3. Use Specification

The use specification documents the context of use for the device. It must cover:

- **Intended use and indications** — the device's medical purpose
- **Intended user population** — characteristics (training, experience, language, physical and cognitive capabilities, disability considerations) for all user groups (e.g., clinical specialists, general practitioners, lay users, service technicians)
- **Use environment** — the physical and social settings where the device will be used (hospital, clinic, home, emergency, etc.) including noise, lighting, distractions, and time pressure
- **User interface description** — the physical and logical elements of the UI that users will interact with (screens, controls, displays, alarms, outputs)
- **Operating principle** — how the device functions at a level sufficient to support use-error analysis

The use specification is the foundational input to all subsequent URRA and evaluation activities. An inadequately scoped use specification is a common FDA deficiency.

---

## 4. Use-Related Risk Analysis (URRA)

The URRA identifies use errors and use-related hazardous situations by analyzing the interaction between users and the device interface. Key steps:

1. **Task analysis** — decompose all user tasks into steps; identify points where a use error could occur
2. **Use-error identification** — determine what errors users could make at each task step (commission vs. omission; confusion, misread, misinterpretation)
3. **Hazardous situation analysis** — for each use error, determine whether it could lead to a hazardous situation (per ISO 14971 definitions)
4. **Severity assessment** — estimate the severity of potential harm if the hazardous situation leads to harm
5. **Use error risk estimation** — combine probability of use error, probability of hazardous situation given the error, and severity; compare against risk acceptability criteria

The URRA feeds directly into ISO 14971 risk management: use errors that create hazardous situations are recorded as hazards in the Risk Management File (see `03-risk-management.md`). IEC 62366-1 covers only the use-error aspect of foreseeable misuse; other foreseeable misuse scenarios must also be analyzed under ISO 14971.

---

## 5. Critical Task Identification

**Critical tasks** are tasks where incorrect performance — or failure to perform — would or could result in serious harm (patient, user, or bystander). Critical task identification is performed as part of the URRA using a severity-focused analysis.

Criteria for a critical task:
- The task is required for safe and effective use of the device
- An error in performing the task (commission, omission, or incorrect execution) could cause or fail to prevent serious harm
- The severity of harm is assessed **without** crediting training, labeling warnings, or other information controls as the sole mitigation

Critical tasks are:
- Listed explicitly in the usability engineering documentation
- Used to scope summative evaluation (all critical tasks must be covered in summative testing when summative testing is required — see Section 8)
- Used to determine the FDA HF Content guidance category (see Section 10)

> **Threshold note:** Not all tasks with risk are critical tasks. A task that could lead to only non-serious harm, or where a use error is immediately recoverable with no patient consequence, does not meet the critical-task threshold under IEC 62366-1.

---

## 6. UI Specification

The UI specification documents the intended design of the user interface: screens, controls, alarms, alerts, displays, labels, and all elements users interact with. It serves as the design baseline for verification and evaluation.

The UI specification must be developed at a level of fidelity sufficient to support:
- Formative evaluation (usability testing against the design intent)
- Verification that the implemented UI matches the specified design

For software devices, the UI specification typically includes wireframes, screen flows, interaction models, and alarm/alert logic. As an output of the design control process (21 CFR 820.30(d)), the UI specification is a design output that must meet the design inputs (user needs and safety requirements).

---

## 7. Formative Evaluation

Formative evaluations are exploratory, iterative usability studies conducted during development to identify and correct usability problems **before** finalizing the design. Key characteristics:

- **No fixed participant count:** Sample sizes are determined based on the goals of each study; 5–10 participants per user group per round is common, but the standard does not mandate a number
- **Representative participants:** Drawn from the intended user populations defined in the use specification
- **Realistic conditions or simulations:** May use prototypes, wireframes, or partial implementations
- **Iterative:** Multiple rounds are typically conducted as the design evolves; findings from each round should feed design improvements
- **Documented findings:** Each formative study must document the protocol, participants (anonymized), tasks, observed use errors, and design changes made in response

Formative evaluations are not pass/fail; they are diagnostic tools. Evidence of formative evaluation is required in the HFE/UE submission documentation and demonstrates that usability risks were proactively managed during design.

---

## 8. Summative (Validation) Evaluation

The summative evaluation is the final, confirmatory usability study conducted with production-equivalent UI (or a validated simulation thereof) under realistic conditions. Its purpose is to generate **objective evidence** that intended users can safely and effectively perform all critical tasks.

### When summative evaluation is required

Summative evaluation is required when the device has critical tasks (see Section 5) and the Content guidance Category 3 applies (see Section 10). The 2026 final Content guidance adds **Decision Point D**: a device with a simple UI and critical tasks but a well-established safe-use history may be able to avoid summative validation with adequate written rationale; verify the exact conditions live in the final guidance.

### Summative evaluation design

- **Participants:** Representative users from all intended user populations; sample size must be sufficient to characterize use errors; the HF guidance recommends a minimum of 15 per distinct user group as a starting point
- **Tasks:** All critical tasks must be included; non-critical tasks may also be included for completeness
- **Conditions:** Realistic simulated use environment; production-equivalent UI
- **Observer protocol:** Observers must not coach participants; close-call use errors must be recorded
- **Success criteria:** Pre-specified in the evaluation plan; typically based on acceptable use-error rates and residual risk for each critical task

### Summative evaluation report

The report must document: protocol, participants (anonymized demographics and qualification criteria), tasks, observed use errors, near-misses, close-calls, root-cause analysis, and a summary judgment of whether the UI can be used safely and effectively. Unresolved use errors must be dispositioned in the Risk Management File.

---

## 9. Usability Engineering File (UEF)

The **Usability Engineering File (UEF)** is the master compilation of all records produced by the usability engineering process. It is not a single document but a collection that includes or references:

- Use specification
- URRA (including task analysis, use-error identification, hazardous situation analysis, severity assessment)
- Critical task list
- UI specification
- UI evaluation plan
- Formative evaluation protocol(s) and reports
- Summative evaluation protocol and report (if conducted)
- Summary of design changes made in response to usability findings
- Residual use-error risk assessment and disposition

The UEF is maintained as a quality record and submitted to FDA (in whole or as a summary report, depending on the Content guidance category) as part of the 510(k) submission.

---

## 10. FDA HF Content Guidance — Categories 1, 2, and 3

The FDA "Content of Human Factors Information in Medical Device Marketing Submissions" guidance (final May 29, 2026; effective August 1, 2026) establishes three submission categories based on the nature of the modification or device and the presence of critical tasks:

| Category | Trigger | Required submission content |
|----------|---------|----------------------------|
| **Category 1** | Modification with **no change** to UI, user population, use environment, training requirements, or labeling | Summary statement only; no HFE/UE report required |
| **Category 2** | New device **without** critical tasks, OR modification that does **not** add or impact critical tasks | Abbreviated HFE/UE report; **no summative validation testing required** |
| **Category 3** | New device **with** critical tasks, OR modification that adds or significantly impacts critical tasks | Comprehensive HFE/UE report including summative validation testing results |

> **Decision Point D (2026 final guidance):** The final guidance adds a decision point allowing Category 3 devices with simple UIs and a well-established safe-use history to potentially avoid summative validation with documented rationale. Verify the exact conditions and applicability in the final guidance text at `fda.gov`.

### Determining the category

1. Is this a modification or a new device?
2. Does the device (or modification) involve any change to the user interface, user population, use environment, training requirements, or labeling?
3. Are there critical tasks (tasks where use error could cause serious harm)?
4. Does the modification add, remove, or significantly impact any critical task?

The category determination must be documented in the HFE/UE submission content and justified with reference to the Content guidance.

### Risk-proportionate depth

The Content guidance requires that the **depth and rigor of HFE/UE documentation scale with risk.** A device with a simple, low-risk UI and no critical tasks (Category 2) requires far less documentation than a device with complex critical tasks (Category 3). However, even Category 2 submissions must provide an abbreviated HFE/UE report covering the use specification, task analysis, and rationale for the absence of critical tasks.

---

## 11. Integration with Risk Management

Use errors identified through the URRA that create hazardous situations must be **integrated into the ISO 14971 Risk Management File** (see `03-risk-management.md`). IEC 62366-1 and ISO 14971 are complementary:

- IEC 62366-1 covers **use-error hazards** — hazardous situations arising from errors in device use
- ISO 14971 covers **all hazards** — including use errors, technical failures, environmental hazards, and security threats
- Use-error risk controls implemented through UI design changes (e.g., simplified workflow, differentiated controls, confirmation dialogs) must be documented as risk controls in the RMF and verified for effectiveness
- Residual use-error risks must be evaluated against ISO 14971 acceptability criteria

> **Note on information for safety:** Warnings, contraindications, and training materials are the **lowest-priority** risk control category under ISO 14971 (Clause 7.1(c)). Labeling alone is not an adequate risk control for use errors with serious harm potential when higher-priority design controls are practicable.

---

## 12. Proportionality Considerations

HFE/UE rigor should be proportionate to the complexity of the UI and the severity of potential use-related harm. For a software device with a simple user interface and no critical tasks:

- Minimum baseline: use specification + URRA determining no critical tasks exist + rationale → Category 2 determination → abbreviated HFE/UE report
- Formative evaluation: strongly encouraged even for Category 2 devices; evidence of iterative UI refinement demonstrates good engineering practice
- Summative evaluation: not required for Category 2; required for Category 3

As UI complexity, user population diversity (lay users vs. clinical specialists), or severity of potential use-related harm increases, proportionate escalation toward comprehensive Category 3 documentation with summative validation is expected.

---

## 13. Required artifacts

> The audit uses this checklist to verify that usability engineering documentation is complete, covers the full IEC 62366-1 process, and aligns with the FDA Content guidance category for this device. Items carry the primary citation.

- [ ] **Use specification** — documents intended use/indications, intended user population(s) with relevant characteristics, use environment(s), UI description, and operating principle. _Cite: IEC 62366-1:2015+AMD1:2020, Clause 5.1; FDA "Applying Human Factors…" Feb 3, 2016._
- [ ] **Use-Related Risk Analysis (URRA)** — task analysis and use-error identification for all user tasks; hazardous situations and severity assessment for each use error; use-error risks entered into the ISO 14971 Risk Management File. _Cite: IEC 62366-1:2015+AMD1:2020, Clause 5.3–5.4; FDA "Applying Human Factors…" Feb 3, 2016._
- [ ] **Critical task identification** — explicit list of tasks whose incorrect or failed execution could result in serious harm; severity-focused analysis; used to scope summative evaluation and determine Content guidance category. _Cite: IEC 62366-1:2015+AMD1:2020, Clause 5.4; FDA "Content of Human Factors Information…" final May 29, 2026._
- [ ] **UI specification** — documented intended design of all user-interface elements (screens, controls, alarms, alerts, displays, labels) at sufficient fidelity for verification and evaluation; design output per 21 CFR 820.30(d). _Cite: IEC 62366-1:2015+AMD1:2020, Clause 5.6._
- [ ] **Formative evaluation protocol(s) and report(s)** — iterative usability studies during development; representative participants; documented findings and design changes; demonstrates proactive usability risk management. _Cite: IEC 62366-1:2015+AMD1:2020, Clause 5.7; FDA "Applying Human Factors…" Feb 3, 2016._
- [ ] **Summative (validation) evaluation protocol and report** — required when Category 3 applies; conducted with production-equivalent UI under realistic conditions; covers all critical tasks with representative users; pre-specified success criteria; documents use errors, near-misses, root-cause analysis, and safety conclusion. _Cite: IEC 62366-1:2015+AMD1:2020, Clause 5.9; FDA "Content of Human Factors Information…" final May 29, 2026._
- [ ] **Usability Engineering File (UEF)** — master compilation containing or referencing all usability engineering records (use specification, URRA, critical task list, UI specification, evaluation plans, formative reports, summative report, residual risk disposition). _Cite: IEC 62366-1:2015+AMD1:2020, Clause 4.1; FDA "Applying Human Factors…" Feb 3, 2016._
- [ ] **HF Content guidance category determination** — documented justification of Category 1, 2, or 3 based on whether the device is new or a modification, whether critical tasks exist, and whether modifications affect critical tasks; reference to Decision Point D rationale if applicable. _Cite: FDA "Content of Human Factors Information in Medical Device Marketing Submissions," final May 29, 2026 (effective Aug 1, 2026)._

---

*End of `07-usability-human-factors.md`*
