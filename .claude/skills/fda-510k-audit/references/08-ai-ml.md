# AI/ML — Good Machine Learning Practice and Predetermined Change Control Plans

**Purpose:** Establishes a proportionality gate for AI/ML scope determination, describes Good Machine Learning Practice (GMLP) alignment requirements when AI/ML is in regulatory scope, and provides a checklist of required artifacts including the conditions under which a PCCP applies.

> Written against FDA guidance current as of 2026-06. Verify currency and any FDA consensus-standard recognition numbers against live FDA sources before relying on them.

---

## Table of Contents

1. [Proportionality Gate — Is AI/ML In Regulatory Scope?](#1-proportionality-gate--is-aiml-in-regulatory-scope)
2. [Governing Guidance and Statutory Basis](#2-governing-guidance-and-statutory-basis)
3. [Good Machine Learning Practice (GMLP) — Ten Principles](#3-good-machine-learning-practice-gmlp--ten-principles)
4. [Algorithm and Data Description](#4-algorithm-and-data-description)
5. [Reference Standard and Ground Truth](#5-reference-standard-and-ground-truth)
6. [Predetermined Change Control Plan (PCCP)](#6-predetermined-change-control-plan-pccp)
7. [Adaptive vs. Nonadaptive ML](#7-adaptive-vs-nonadaptive-ml)
8. [Proportionate Treatment for Supporting ML Functions](#8-proportionate-treatment-for-supporting-ml-functions)
9. [Required artifacts](#9-required-artifacts)

---

## 1. Proportionality Gate — Is AI/ML In Regulatory Scope?

**Before applying any requirements in this domain, determine whether an AI/ML function is within regulatory scope for this device.**

| Scenario | Regulatory treatment |
|----------|---------------------|
| No AI/ML component is present in the device | **Mark this domain N-A.** No AI/ML documentation is required. |
| AI/ML component is present but is used solely for internal engineering purposes (e.g., automated test generation, build tooling) and is not part of the device as cleared | **Mark this domain N-A.** Internal-only AI/ML tools are not device software functions. |
| AI/ML performs a supporting function (e.g., preprocessing, quality filtering) whose output feeds a deterministic primary path — and this supporting function is **not** itself a labeled clinical claim | **Proportionate treatment** — see Section 8. Full GMLP documentation and PCCP are disproportionate; targeted GMLP coverage is required. |
| AI/ML directly produces a clinical output (diagnosis, detection, treatment recommendation, classification result) that appears in device labeling | **Full in-scope** — all sections of this domain apply. |

> **Source:** Device profile AI/ML in-scope determination (see `00-device-profile-guide.md`, Section 7). The scope gate must be resolved in the device profile before evaluating this domain.

---

## 2. Governing Guidance and Statutory Basis

| Source | Status |
|--------|--------|
| **GMLP Guiding Principles** (FDA, Health Canada, MHRA; October 27, 2021) | Non-binding best-practice principles; 10 principles covering the AI/ML device lifecycle. IMDRF N88:2025 addresses GMLP in the international framework. |
| **PCCP Final Guidance** — "Marketing Submission Recommendations for a Predetermined Change Control Plan for AI-Enabled Device Software Functions" | Final December 2024 (Federal Register December 4, 2024). Voluntary; applies only when the submitter seeks pre-authorization for future model changes. |
| **FD&C Act §515C** (21 U.S.C. 360e-4) | Statutory basis for PCCP; added by FDORA §3308. Authorizes FDA to approve PCCPs permitting pre-specified AI/ML modifications without a new submission. |
| **AI Lifecycle Draft Guidance** — "Artificial Intelligence-Enabled Device Software Functions: Lifecycle Management and Marketing Submission Recommendations" | Draft January 6, 2025 (comments due April 7, 2025). Covers device description, UI, labeling, risk, data management, model description, validation, performance monitoring, cybersecurity, transparency, and bias across the Total Product Lifecycle. **Verify current status** (draft vs. final) at `fda.gov` before relying on it. |

---

## 3. Good Machine Learning Practice (GMLP) — Ten Principles

The GMLP Guiding Principles (October 27, 2021) establish 10 non-binding principles for responsible development and deployment of AI/ML-enabled devices:

| # | Principle | Key submission implications |
|---|-----------|----------------------------|
| 1 | **Multidisciplinary expertise across the TPLC** | Document team composition (clinical, engineering, regulatory, data science, end-user expertise) |
| 2 | **Good software engineering and security practices** | Software development per IEC 62304; cybersecurity per 524B; version control and reproducibility |
| 3 | **Representative data management** | Training and test datasets representative of the intended use population, subgroups, acquisition conditions, and clinical settings |
| 4 | **Training/test independence** | Strict separation of training, validation, and test data; no data leakage; test set held out until final performance assessment |
| 5 | **Reference datasets and best-available methods** | Reference standard (ground truth) defined using best-available clinical methods; documented and justified |
| 6 | **Model design tailored to data and intended use** | Algorithm selection, architecture, hyperparameters documented; bias and fairness considerations addressed |
| 7 | **Human-AI team performance focus** | Device evaluated in context of its intended workflow; human oversight documented; failure-mode handling communicated to users |
| 8 | **Testing under clinically relevant conditions** | Performance testing conducted under conditions representative of the clinical deployment environment (equipment, protocols, population) |
| 9 | **Clear essential information to users** | Labeling and IFU communicate algorithm limitations, intended use constraints, input requirements, and expected outputs clearly |
| 10 | **Monitor deployed models and manage re-training risk** | Post-market monitoring plan for model performance; process for detecting and responding to performance drift |

---

## 4. Algorithm and Data Description

When AI/ML is in regulatory scope, the submission must include a description of the algorithm and its development data sufficient for FDA to evaluate safety and effectiveness. Required content:

### Algorithm description

- Architecture type and rationale (e.g., convolutional neural network, random forest, ensemble; choice justified for the intended use)
- Input requirements: data type, format, resolution, acquisition parameters
- Output: what the algorithm produces (score, classification, detection coordinates, segmentation mask) and how output is presented to users
- Decision threshold(s): value(s) at which the algorithm output triggers a clinical recommendation or alert; basis for threshold selection
- Locked vs. adaptive status: whether model parameters are fixed at submission (locked/nonadaptive) or update post-deployment (adaptive)
- Software version and configuration management: algorithm version, commit hash or equivalent, build artifacts tracked in configuration management

### Training and validation data

- Data sources, collection sites, imaging equipment, protocols, and time periods
- Dataset size, class balance, and demographic representation (age, sex, race/ethnicity, relevant clinical subgroups)
- Any data augmentation, preprocessing, or label harmonization applied
- Train/validation/test split methodology; confirmation that the test set was held out and not used for any model selection or hyperparameter tuning

---

## 5. Reference Standard and Ground Truth

The reference standard (ground truth) is the independent, clinically accepted definition of the condition the AI/ML algorithm is intended to detect, classify, or measure. It is the basis for determining whether algorithm outputs are correct.

### Requirements for the reference standard

- **Clinical validity:** The reference standard must be the best-available method for establishing truth in the clinical context (e.g., histopathology for cancer detection; expert consensus read for radiological findings; clinical outcome for diagnostic classifications)
- **Independence:** The reference standard must be established independently of the algorithm's output; algorithm output must not influence reference standard assignment
- **Documentation:** The reference standard definition, the method of establishment, and any adjudication process (e.g., majority-reader consensus, specialist panel) must be documented
- **Limitations acknowledged:** Known limitations of the reference standard (imperfect sensitivity/specificity, inter-rater variability) must be disclosed and their impact on performance claims assessed

### Performance metrics

Performance metrics must be appropriate to the clinical task and the class distribution in the test dataset:
- Classification tasks: sensitivity, specificity, positive predictive value (PPV), negative predictive value (NPV), area under the ROC curve (AUC), confusion matrix
- Detection tasks: detection rate, false positive per image/scan, FROC curve
- Segmentation tasks: Dice similarity coefficient, Hausdorff distance
- Regression tasks: bias, limits of agreement, RMSE

Confidence intervals must be reported. Subgroup analyses by clinically relevant strata (imaging equipment type, patient demographics, clinical setting) are expected.

---

## 6. Predetermined Change Control Plan (PCCP)

A PCCP is a **voluntary** submission element that pre-authorizes specific future modifications to an AI/ML-enabled device. It is appropriate **only** when the submitter intends to make pre-specified changes to the device's AI/ML components post-clearance without submitting a new 510(k) for each pre-authorized change.

> **PCCP is not required and should not be included merely because the device contains AI/ML.** It is a mechanism for pre-authorizing planned future changes. If no future modifications are pre-planned or pre-specifiable at the time of submission, a PCCP is not applicable and should not be included.

### Statutory basis

FD&C Act §515C (21 U.S.C. 360e-4), added by FDORA §3308. Authorizes FDA to approve a PCCP as part of a marketing submission; modifications that fall within the approved PCCP do not require a new submission.

### Three components of a PCCP (per the December 2024 final guidance)

1. **Description of Modifications** — specific planned changes to the AI/ML algorithm (e.g., model retraining on expanded data, architectural changes, output threshold adjustments); frequency; automated safeguards; manual review checkpoints
2. **Modification Protocol** — detailed procedures for executing each modification type: data management, retraining methodology, performance evaluation and V&V, update and user-communication procedures, bias mitigation, and reference standard/ground truth confirmation
3. **Impact Assessment** — analysis of the benefits and risks of the planned modifications, including mitigations for identified risks; demonstrates that pre-authorized changes will not introduce unacceptable safety or effectiveness concerns

### PCCP scope limits

- Only modifications that are specific, foreseeable, and adequately characterized at submission time may be included
- Modifications outside the approved PCCP require a new submission
- The PCCP does not remove post-market surveillance obligations (GMLP Principle 10 monitoring applies to all in-scope AI/ML)

---

## 7. Adaptive vs. Nonadaptive ML

This distinction directly affects both product code eligibility and PCCP applicability:

| Type | Definition | Submission treatment |
|------|-----------|---------------------|
| **Nonadaptive (locked)** | Model parameters are fixed at submission; outputs are deterministic for a given input | Standard 510(k) covers the device as cleared; PCCP only if pre-planning future model updates |
| **Adaptive** | Model parameters update based on new data during deployment | A PCCP may be used (voluntarily) to pre-authorize updates without a new submission; without one, each qualifying modification may require a new submission |

> **Product code note:** Certain product codes (e.g., QIH — automated radiological image processing software under 892.2050) explicitly require **nonadaptive** ML; adaptive algorithms are excluded from scope. Verify product code scope live in the FDA Product Classification Database before assigning a code.

---

## 8. Proportionate Treatment for Supporting ML Functions

For a device where AI/ML performs a supporting, non-diagnostic function (e.g., a nonadaptive classifier behind a deterministic primary path that is not itself a labeled clinical claim), proportionate GMLP documentation focuses on the highest-impact principles:

**Must include:**
- **GMLP Principle 2** — documented software engineering, version control, and security practices for the ML component (per IEC 62304 and cybersecurity requirements)
- **GMLP Principles 3 and 4** — training/test data representativeness (relevant strata: equipment types, protocols, clinical settings) and strict train/test independence
- **GMLP Principle 8** — documented performance metrics (accuracy, precision, recall, confusion matrix, AUC as applicable) on a held-out test set under clinically relevant conditions
- **GMLP Principles 7 and 9** — documentation of the fallback behavior if the ML component fails, deterministic/human oversight as the primary path, and user communication of limitations

**Proportionate scope — OPTIONAL or disproportionate for a simple supporting ML function:**
- PCCP: applicable only if future model changes are pre-planned; do not include merely because AI/ML is present
- Full clinical reader studies with human readers: disproportionate for a non-diagnostic supporting function
- Demographic bias studies (patient-population-level): disproportionate; technical-strata representativeness (equipment, protocol, acquisition parameters) is the proportionate analogue

---

## 9. Required artifacts

> The audit uses this checklist to verify that AI/ML documentation covers GMLP alignment, algorithm and data description, reference standard, and PCCP (when applicable). If AI/ML is not in regulatory scope per the device profile, mark this domain N-A and no further items apply. Items carry the primary citation.

**Scope gate**
- [ ] **AI/ML in-scope determination** — documented determination from the device profile of whether any AI/ML function is in regulatory scope (part of the device's medical purpose claim in labeling); if N-A, mark domain N-A and stop. _Cite: FDA GMLP Guiding Principles, Oct 27, 2021; see `00-device-profile-guide.md`, Section 7._

**When in scope — GMLP alignment**
- [ ] **GMLP alignment statement** — for each of the 10 GMLP principles, documented description of how the device development and deployment practices align with the principle; proportionate to the role and risk level of the AI/ML function. _Cite: FDA/Health Canada/MHRA GMLP Guiding Principles, Oct 27, 2021._
- [ ] **Good software engineering and security practices for the ML component** — ML component developed under IEC 62304 software lifecycle controls; version-controlled, reproducible training pipeline; cybersecurity controls applied per Section 524B (if cyber device). _Cite: GMLP Principle 2; IEC 62304:2006+AMD1:2015, Clause 5; FD&C Act §524B._

**Algorithm and data description**
- [ ] **Algorithm description** — architecture type and rationale; input/output specification; decision threshold(s) with basis; locked vs. adaptive status; software version and configuration management traceability. _Cite: FDA GMLP Guiding Principles, Oct 27, 2021, Principles 2 and 6._
- [ ] **Training and test dataset description** — data sources, sites, equipment, protocols, time periods; dataset size and class balance; demographic and technical strata representation; train/validation/test split with independence confirmation; any preprocessing or augmentation described. _Cite: GMLP Principles 3 and 4._

**Reference standard / ground truth**
- [ ] **Reference standard definition and justification** — clinically accepted ground-truth method documented and justified; independence from algorithm output confirmed; adjudication process described; known limitations acknowledged. _Cite: GMLP Principle 5._
- [ ] **Performance metrics on held-out test set** — sensitivity, specificity, AUC, or task-appropriate metrics; confidence intervals; subgroup analyses by clinically relevant strata; results from a held-out test set not used during model development. _Cite: GMLP Principle 8._

**Human oversight and deployment**
- [ ] **Human-AI oversight documentation** — intended workflow and user role relative to the AI/ML output; failure-mode handling and fallback behavior; user information (GMLP Principle 9 alignment). _Cite: GMLP Principles 7 and 9._
- [ ] **Post-deployment monitoring plan** — method for monitoring model performance in the field; criteria for detecting performance drift; process for re-training or update if performance degrades. _Cite: GMLP Principle 10._

**PCCP (only when pre-authorizing future changes — voluntary)**
- [ ] **PCCP — Description of Modifications** — specific, foreseeable planned changes; frequency; automated and manual safeguards; scope boundaries. _Cite: FD&C Act §515C (21 U.S.C. 360e-4); PCCP final guidance, Dec 2024._
- [ ] **PCCP — Modification Protocol** — data management, retraining, performance evaluation/V&V, update and user-communication procedures, bias mitigation, ground-truth confirmation. _Cite: FD&C Act §515C; PCCP final guidance, Dec 2024._
- [ ] **PCCP — Impact Assessment** — benefits/risks of planned modifications; mitigations for identified risks; demonstration that pre-authorized changes maintain acceptable safety and effectiveness. _Cite: FD&C Act §515C; PCCP final guidance, Dec 2024._

---

*End of `08-ai-ml.md`*
