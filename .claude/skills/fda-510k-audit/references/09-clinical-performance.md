# Clinical Performance

**Purpose:** Describes the clinical performance testing framework for SaMD and imaging software, including performance test plan and report requirements, reference standard and ground-truth methodology, test-dataset representativeness and independence, standalone vs. reader performance design, and guidance-specific obligations for detection and diagnosis devices.

> Written against FDA guidance current as of 2026-06. Verify currency and any FDA consensus-standard recognition numbers against live FDA sources before relying on them.

---

## Table of Contents

1. [Governing Guidance](#1-governing-guidance)
2. [Clinical Performance vs. Bench Performance](#2-clinical-performance-vs-bench-performance)
3. [SaMD Clinical Evaluation Framework](#3-samd-clinical-evaluation-framework)
4. [Performance Test Plan](#4-performance-test-plan)
5. [Reference Standard and Ground Truth](#5-reference-standard-and-ground-truth)
6. [Test Dataset — Representativeness and Independence](#6-test-dataset--representativeness-and-independence)
7. [Standalone vs. Reader Performance Studies](#7-standalone-vs-reader-performance-studies)
8. [CADe and Clinical Performance Guidance](#8-cade-and-clinical-performance-guidance)
9. [Performance Test Report](#9-performance-test-report)
10. [Required artifacts](#10-required-artifacts)

---

## 1. Governing Guidance

| Source | Status |
|--------|--------|
| **FDA "Software as a Medical Device (SaMD): Clinical Evaluation"** | Final guidance, December 8, 2017. Adopts the IMDRF N41 framework for SaMD clinical evaluation; applies to software-only devices (SaMD) across all intended uses. |
| **FDA "Clinical Performance Assessment: Considerations for Computer-Assisted Detection Devices Applied to Radiology Images and Radiology Device Data in Premarket Notification (510(k)) Submissions"** | Final guidance, September 28, 2022. Applicable when the device performs detection or diagnosis functions on radiological images. Verify currency at `fda.gov`. |
| **IMDRF N12FINAL:2014** | SaMD risk categorization framework (significance of information × state of healthcare condition); informs rigor of clinical evaluation, not a direct FDA classification. |
| **IMDRF N41** | SaMD clinical evaluation framework; adopted by FDA in the December 2017 guidance. |

> **Scope note:** Apply the CADe clinical performance guidance (September 28, 2022) when the device performs computer-assisted detection or diagnosis on radiology images. For other device types, rely on the SaMD Clinical Evaluation guidance (December 8, 2017) as the primary framework. When both apply, they are complementary.

---

## 2. Clinical Performance vs. Bench Performance

**Clinical performance** evidence demonstrates that the device performs its intended medical function on clinical data under clinically realistic conditions. It is distinct from bench performance (technical verification in a controlled or simulated environment):

| Evidence type | Purpose | Typical form |
|---------------|---------|-------------|
| **Bench / analytical performance** | Demonstrates technical accuracy under controlled conditions (sensitivity, specificity, precision on a curated dataset with known ground truth) | Algorithm performance on a labeled dataset; verified output format, edge cases |
| **Clinical performance** | Demonstrates that the device performs its intended function in the clinical context in which it will be used | Reader study or standalone performance study using retrospective or prospective clinical data representative of the intended clinical population and workflow |

Both types of evidence are typically required for a 510(k) submission. Bench performance alone is generally not sufficient to establish the clinical validity of a diagnostic or detection claim.

---

## 3. SaMD Clinical Evaluation Framework

The FDA SaMD Clinical Evaluation guidance (December 8, 2017) adopts the IMDRF N41 framework and describes three types of clinical evidence appropriate to different SaMD risk categories:

### Valid Clinical Association

Establishes that the software output is clinically meaningful — that there is a valid, scientifically established relationship between the device's output and the clinical condition or physiological state it is intended to assess. Evidence may include published literature, clinical studies, or analytical validation.

### Analytical Validation

Demonstrates that the software accurately processes input data and generates repeatable, reproducible, and accurate output. For diagnostic algorithms, this includes performance metrics (sensitivity, specificity, AUC) on a well-characterized dataset.

### Clinical Validation

Demonstrates that the software performs as intended in the target clinical population and setting. Clinical validation addresses:
- Performance in the clinical population the device is intended for
- Performance across the range of clinical conditions, imaging equipment, and protocols specified in the intended use
- Confirmation that the device's output supports safe and effective clinical decisions in actual practice

The level of clinical validation evidence required scales with the IMDRF risk category of the SaMD (Category I through IV based on the significance of the information provided × the severity of the condition addressed). Higher-category devices require more robust clinical validation.

---

## 4. Performance Test Plan

A prospective performance test plan must be established before data collection or analysis begins. The plan specifies all aspects of the performance evaluation in advance to prevent outcome-dependent protocol changes (analytical or study bias).

### Required elements of a performance test plan

- **Objective and hypotheses** — specific performance claims to be tested; null and alternative hypotheses; primary and secondary endpoints
- **Device under test** — version, configuration, software lock; describe any differences between the tested version and the proposed cleared version
- **Patient/case selection criteria** — inclusion and exclusion criteria; case sources; planned sample size with statistical justification
- **Reference standard definition** — how ground truth will be established (see Section 5)
- **Study design** — retrospective vs. prospective; standalone vs. reader study (see Section 7); multi-reader multi-case (MRMC) design if applicable; reader selection and qualification
- **Performance metrics** — primary and secondary metrics; statistical methods for confidence intervals and subgroup analyses
- **Pre-specified subgroup analyses** — analyses by clinically relevant strata (imaging modality, equipment manufacturer, acquisition protocol, patient demographics, disease severity)
- **Failure modes and handling** — pre-specified criteria for excluding cases (e.g., uninterpretable images) and rationale

> **Lock the plan before analysis:** The performance test plan must be finalized and approved before the test dataset is analyzed by the algorithm. Protocol changes after analysis begins must be declared, justified, and reported as protocol amendments.

---

## 5. Reference Standard and Ground Truth

The reference standard (ground truth) is the independent, clinically accepted method for determining the true state of the condition the device is evaluating. All performance metrics are computed relative to the reference standard.

### Establishing ground truth for imaging software

- **Pathology:** For cancer detection/classification, histopathology or cytopathology is the highest-quality reference standard where available
- **Expert clinical consensus:** Where pathology is unavailable or impractical, consensus reads by independent specialist readers (radiologists, cardiologists, or other relevant specialists) using predetermined adjudication rules constitute an accepted reference standard; document the number of readers, their qualifications, and the adjudication procedure
- **Definitive imaging standard:** In some contexts, a superior or follow-up imaging modality may serve as the reference (e.g., biopsy correlation, high-resolution follow-up imaging); justify the reference standard as best-available
- **Clinical outcome:** For some SaMD categories, clinical outcome (treatment response, long-term follow-up) is the appropriate ground truth; prospective study design is typically required

### Requirements for the reference standard

- **Independence from the algorithm under test:** Ground truth must be established without knowledge of the algorithm's output; reader blinding must be documented
- **Prospective definition:** The reference standard method must be specified in the performance test plan before data analysis begins
- **Inter-rater reliability:** For reader-established reference standards, inter-reader agreement (e.g., kappa, ICC) must be reported
- **Limitations acknowledged:** No reference standard is perfect; known limitations (sensitivity/specificity, inter-rater variability, impracticality of biopsy confirmation) must be disclosed and their impact on performance claim validity assessed

---

## 6. Test Dataset — Representativeness and Independence

### Representativeness

The test dataset must be representative of the **full scope of the intended use** as described in the device's Indications for Use statement. Representativeness requires:

- **Clinical population:** Case mix across disease severity, presentation subtypes, comorbidities, and relevant patient demographics (age, sex, body habitus where clinically relevant)
- **Imaging equipment:** If the device processes images from multiple scanner manufacturers, field strengths, protocols, or acquisition parameters, the test dataset must sample across this technical variation; single-vendor or single-site datasets are generally insufficient for a broad intended use claim
- **Clinical settings:** Cases from multiple clinical sites representative of the range of deployment settings (academic medical center, community hospital, outpatient clinic) when the intended use spans multiple settings
- **Negative cases:** The case mix must include an appropriate proportion of negative (disease-absent) cases consistent with the prevalence expected in the intended use population; an inflated prevalence in the test dataset will produce optimistically biased PPV/NPV estimates

### Independence

- **Train/test independence:** Cases used to develop (train, tune, or select) the algorithm must be strictly excluded from the performance test dataset; any data leakage invalidates the performance claim
- **Site independence:** Ideally, the performance test dataset includes cases from sites that did not contribute to algorithm training, to assess generalizability
- **Temporal independence:** Where feasible, including retrospective and prospective cases or cases from different collection time periods strengthens the independence claim

### Dataset size and statistical justification

The test dataset must be large enough to:
- Achieve pre-specified confidence interval widths for primary performance metrics
- Support pre-specified subgroup analyses with adequate power
- Meet sample size recommendations in applicable FDA guidance (the CADe guidance provides specific direction for detection device submissions — verify live)

Statistical justification for the planned sample size must be included in the performance test plan.

---

## 7. Standalone vs. Reader Performance Studies

### Standalone performance

A standalone study evaluates the algorithm's output against the reference standard **without** a human reader in the loop. Standalone metrics (sensitivity, specificity, AUC, detection rate) characterize the algorithm's technical accuracy.

Standalone performance is the minimum performance evidence required for most imaging software submissions. It is appropriate for:
- Decision-support devices where the algorithm output is an input to the clinician's decision (clinician retains final authority)
- Devices where the workflow does not involve a reader comparison step

### Reader study (with-device vs. without-device comparison)

A reader study compares clinical performance — diagnostic accuracy, sensitivity, specificity, or other metrics — **with** vs. **without** the device. Reader studies address the question FDA ultimately cares about: does the device improve (or at least not harm) clinical outcomes for patients when used as intended?

Reader studies are expected or required when:
- The device makes or substantially influences a clinical decision (not merely a decision-support input among many)
- The predicate was supported by reader study evidence and the submission needs to demonstrate equivalent clinical performance
- The CADe or SaMD clinical performance guidance for the device type specifies reader study evidence

**Multi-reader multi-case (MRMC) designs** are the preferred statistical framework for reader studies because they account for both reader variability and case variability; FDA guidance and the CADe guidance discuss MRMC methodology. Verify the current FDA statistical approach in applicable guidance before designing the study.

### Standalone performance as a surrogate for clinical performance

Standalone performance may be accepted as a surrogate for clinical performance when:
- The clinical validity of the algorithm output has been established (valid clinical association)
- The device's role in the clinical workflow does not require demonstration of incremental benefit over unaided clinicians
- Applicable FDA guidance for the device type explicitly accepts standalone performance as sufficient

Do not assume standalone performance will be accepted as sufficient for all device types; verify the applicable guidance and any predicate study design.

---

## 8. CADe and Clinical Performance Guidance

The FDA guidance "Clinical Performance Assessment: Considerations for Computer-Assisted Detection Devices Applied to Radiology Images and Radiology Device Data in Premarket Notification (510(k)) Submissions" (final September 28, 2022) applies to devices that perform **computer-assisted detection (CADe)** — that is, devices that identify areas of concern in radiology images and prompt the user for further review.

Key provisions of the CADe guidance (verify currency and full text at `fda.gov` before relying on these):

- **Study design:** Addresses both standalone and reader performance study designs for CADe devices; describes MRMC methodology as the preferred approach for multi-reader studies
- **Performance metrics:** Specifies detection rate (sensitivity), false positive rate (per image or per case), and free-response receiver operating characteristic (FROC) analysis as primary performance metrics for detection devices
- **Reference standard:** Provides guidance on establishing ground truth for radiological lesion detection claims
- **Dataset requirements:** Addresses case selection, disease prevalence, and multi-site requirements for CADe submissions
- **Documentation of the algorithm output:** Addresses how the CADe device displays or communicates its outputs to readers and the role of labeling in characterizing CADe performance

> **When the CADe guidance applies:** Use this guidance when the device is a Class II 510(k) device under product codes within 892.2080 (QFM, computer-aided triage/notification) or 892.2090 (QDQ, QBS, computer-aided detection/diagnosis). Verify the applicable product code and guidance at `fda.gov` before relying on this association. For devices classified under other product codes (e.g., LLZ or QIH under 892.2050), the SaMD Clinical Evaluation guidance is the primary framework.

---

## 9. Performance Test Report

The performance test report documents the execution and results of the performance evaluation as specified in the performance test plan. It must include:

- **Summary of the plan** — brief description of the protocol and any amendments; reference to the plan document
- **Dataset description** — final dataset characteristics (case counts by class, site, equipment, demographic subgroups); comparison to the planned dataset; documentation of any case exclusions with reasons
- **Reference standard application** — how ground truth was established for each case; inter-reader agreement statistics (if applicable); blinding confirmation
- **Results — primary performance metrics** — point estimates and 95% confidence intervals for all primary metrics; subgroup analysis results; statistical comparisons (if reader study)
- **Results — secondary metrics and analyses** — all pre-specified secondary endpoints and exploratory analyses; clearly labeled as pre-specified vs. post-hoc
- **Failure mode analysis** — cases where the algorithm failed; characterization of failure patterns; assessment of clinical significance
- **Comparison to predicate (if applicable)** — comparison of the submission device's performance against predicate device performance data; substantial equivalence conclusions
- **Conclusions** — summary judgment on whether performance claims are supported; identification of any unresolved performance limitations and their disposition in the risk management file

---

## 10. Required artifacts

> The audit uses this checklist to verify that clinical performance documentation is complete, covers an adequate test plan and dataset, defines the reference standard independently, and addresses standalone and/or reader performance as appropriate to the device type. Items carry the primary citation.

- [ ] **Performance test plan** — prospective, locked before data analysis; specifies objective, hypotheses, device under test (version/configuration), case selection criteria, reference standard definition, study design (standalone/reader), metrics, statistical methods, pre-specified subgroup analyses, and failure-mode handling. _Cite: FDA "SaMD: Clinical Evaluation," Dec 8, 2017; FDA "Clinical Performance Assessment: Considerations for Computer-Assisted Detection Devices…," Sep 28, 2022 (where applicable)._
- [ ] **Reference standard / ground truth definition** — clinically accepted method (pathology, expert consensus, clinical outcome); independence from algorithm output confirmed; inter-rater reliability documented; limitations acknowledged. _Cite: FDA "SaMD: Clinical Evaluation," Dec 8, 2017; FDA "Clinical Performance Assessment: Considerations for Computer-Assisted Detection Devices…," Sep 28, 2022 (where applicable)._
- [ ] **Test dataset description — representativeness** — case mix covers intended use population (disease severity, subtypes, demographics), imaging equipment variation, clinical setting variation, and appropriate disease prevalence; justification that the dataset is representative of the intended use scope. _Cite: FDA "SaMD: Clinical Evaluation," Dec 8, 2017._
- [ ] **Test dataset description — independence** — confirmation that no test cases were used during algorithm development (training, tuning, or model selection); documentation of data provenance and site independence (if applicable). _Cite: FDA GMLP Guiding Principles, Oct 27, 2021, Principle 4; FDA "SaMD: Clinical Evaluation," Dec 8, 2017._
- [ ] **Statistical justification for sample size** — power calculation or justification for planned case counts; supports pre-specified confidence interval widths and subgroup analyses. _Cite: FDA "Clinical Performance Assessment: Considerations for Computer-Assisted Detection Devices…," Sep 28, 2022 (where applicable)._
- [ ] **Standalone performance results** — primary performance metrics (sensitivity, specificity, AUC, detection rate, or task-appropriate metrics) with 95% confidence intervals; subgroup results; comparison to pre-specified acceptance criteria. _Cite: FDA "SaMD: Clinical Evaluation," Dec 8, 2017._
- [ ] **Reader performance study results (when applicable)** — with-device vs. without-device comparison; MRMC analysis (or equivalent); per-reader and aggregate results; statistical comparison of reader performance with and without the device. _Cite: FDA "Clinical Performance Assessment: Considerations for Computer-Assisted Detection Devices…," Sep 28, 2022 (where applicable); FDA "SaMD: Clinical Evaluation," Dec 8, 2017._
- [ ] **Performance test report** — documents execution vs. plan; dataset final characteristics; reference standard application; primary and secondary results; failure mode analysis; predicate comparison (if applicable); performance conclusions. _Cite: FDA "SaMD: Clinical Evaluation," Dec 8, 2017; FDA "Clinical Performance Assessment: Considerations for Computer-Assisted Detection Devices…," Sep 28, 2022 (where applicable)._

---

*End of `09-clinical-performance.md`*
