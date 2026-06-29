# Risk Management

**Purpose:** Describes the ISO 14971:2019 risk management process as applied to device software submissions, including the integration of security risk (TIR57 / SW96) into the safety Risk Management File, and provides a checklist of required artifacts.

> Written against FDA guidance current as of 2026-06. Verify currency and any FDA consensus-standard recognition numbers against live FDA sources before relying on them.

---

## Table of Contents

1. [Governing Standards and Guidance](#1-governing-standards-and-guidance)
2. [Risk Management Process Overview](#2-risk-management-process-overview)
3. [Risk Management File Structure](#3-risk-management-file-structure)
4. [Risk Analysis (Clause 5)](#4-risk-analysis-clause-5)
5. [Risk Evaluation and Control (Clauses 6–7)](#5-risk-evaluation-and-control-clauses-6-7)
6. [Residual Risk and Overall Residual Risk (Clauses 7–8)](#6-residual-risk-and-overall-residual-risk-clauses-7-8)
7. [Risk Management Report and Post-Production (Clauses 9–10)](#7-risk-management-report-and-post-production-clauses-9-10)
8. [Software-Specific Risk Considerations](#8-software-specific-risk-considerations)
9. [Security Risk Integration](#9-security-risk-integration)
10. [Required artifacts](#10-required-artifacts)

---

## 1. Governing Standards and Guidance

| Standard | Status |
|----------|--------|
| **ISO 14971:2019** (3rd edition) | FDA-recognized. Verify the current recognition number and recognized edition at the FDA Recognized Consensus Standards Database before citing. FDA recognized the 2019 edition approximately January 14, 2020; conformity to the 2007 edition was accepted through December 25, 2022. |
| **ISO/TR 24971:2020** | Companion technical report providing guidance on the application of ISO 14971. Not a standard for conformity; used for interpretive guidance. |
| **AAMI TIR57:2016(R2023)** | Technical information report on security risk management for medical devices; mirrors the ISO 14971 structure for cybersecurity threats and vulnerabilities. Not a standard for conformity; referenced for security risk methodology. |
| **ANSI/AAMI SW96:2023** | Full consensus standard for security risk management in medical devices; FDA recognized November 7, 2023. As of that recognition, TIR57 and TIR97 are supplementary. Verify current recognition number and status live. |

FDA requires the June 2023 software guidance element VI.C to reference an FDA-recognized ISO 14971 (see `02-software-documentation.md`).

---

## 2. Risk Management Process Overview

ISO 14971 defines a **Risk Management Process** that spans the device's entire product lifecycle. The process consists of:

1. **Risk Management Plan** — scoping, lifecycle coverage, responsibilities, risk acceptability criteria
2. **Risk Analysis** — hazard identification, hazardous situation analysis, risk estimation
3. **Risk Evaluation** — comparison of estimated risks against acceptability criteria
4. **Risk Control** — implementation and verification of measures to reduce risk
5. **Residual Risk Evaluation** — post-control evaluation for each hazard and overall
6. **Risk Management Report** — pre-release summary judgment and sign-off
7. **Production and Post-Production Information** — feedback loop for post-market data

The **Risk Management File (RMF)** is the master compilation of all records; it is not a single document but a traceable collection of all plans, analyses, evaluations, and reports.

---

## 3. Risk Management File Structure

The Risk Management File (clause 4 + clause 9) must be established at the outset and maintained throughout the device lifecycle. It contains — or references — every record produced by the risk management process:

- Risk management plan
- Risk acceptability criteria (from top management policy)
- Risk analysis records
- Risk evaluation records
- Risk control implementation and verification records
- Residual risk evaluation
- Overall residual risk evaluation
- Risk management report
- Post-production monitoring plan
- Security risk records (duplicated from security risk management process — see Section 9)

> **Note on technique neutrality:** ISO 14971 does not mandate any specific risk analysis technique. FMEA, FTA, HAZOP, and hybrid approaches are all acceptable. A component-level FMEA alone is typically insufficient — it maps component failure, not patient harm; a system-level analysis connecting failure modes to hazardous situations and patient harm pathways is required.

---

## 4. Risk Analysis (Clause 5)

### Scope of Analysis

The risk analysis must consider (clause 5.2):
- The **intended use** and reasonably **foreseeable misuse** of the device
- The characteristics of the device that could affect safety
- The environment of use, the patient population, and the users

### Hazards and Hazardous Situations

- **Hazard:** A potential source of harm (e.g., incorrect software output, loss of data, delayed display).
- **Hazardous situation:** The circumstance in which people, property, or the environment is exposed to one or more hazards (e.g., a patient receives incorrect treatment based on an erroneous output).
- **Harm:** Physical injury or damage to the health of people, or damage to property or the environment.

The analysis must trace: hazard → hazardous situation → sequence of events → harm.

### Risk Estimation

Risk is estimated as a function of:
- **P1:** Probability of a hazardous situation occurring (given device failure, use error, or cybersecurity compromise)
- **P2:** Probability of the hazardous situation leading to harm
- **Severity:** The seriousness of harm (irreversibility, extent of injury)

Risk = f(P1 × P2, Severity), in the form the organization's risk acceptability matrix prescribes.

> **Software-specific:** For software, the probability that a software failure will occur is typically not estimable statistically (IEC 62304 clause 4.3(a) assumes 100% software failure occurrence for classification purposes). The risk analysis therefore focuses on the **severity** of potential harm and the effectiveness of design mitigations, not on estimating the probability of the software defect itself.

---

## 5. Risk Evaluation and Control (Clauses 6–7)

### Risk Evaluation (Clause 6)

Compare each estimated risk against the organization's documented risk acceptability criteria (established in the risk management plan and top management policy, per the 2019 additions to clause 4). Risks that exceed acceptability require risk control.

### Risk Control (Clause 7)

Risk controls must be implemented in the following **normative priority order** (clause 7.1):

1. **Inherently safe design** — eliminate the hazard or hazardous situation through design; most preferred.
2. **Protective measures** in the device or manufacturing process — reduce the probability or severity of harm; second preferred.
3. **Information for safety** — warnings, contraindications, training, labeling; least preferred and not a substitute for higher-priority controls when they are practicable.

After implementing each control, the risk management process must verify:
- The risk control was implemented correctly (implementation verification)
- The control is effective (effectiveness verification)
- No new hazards were introduced by the control
- The risk from the original hazardous situation is acceptably reduced

---

## 6. Residual Risk and Overall Residual Risk (Clauses 7–8)

### Residual Risk (Clause 7)

The risk remaining after all risk controls have been applied. Each residual risk must be evaluated against the acceptability criteria. If still unacceptable after all practicable risk controls, a benefit-risk analysis is required before proceeding.

### Overall Residual Risk (Clause 8)

A separate, holistic judgment that the **combined** residual risks from all hazards are acceptable in the context of the device's intended use and the benefits of the device. This evaluation must be:
- Performed as a distinct step from the per-hazard residual risk evaluation
- Documented as a conclusion with the rationale
- Considered in terms of the intended benefit to the patient or user

---

## 7. Risk Management Report and Post-Production (Clauses 9–10)

### Risk Management Report (Clause 9)

A summary document completed before device release that:
- Confirms the risk management plan was implemented as intended
- Confirms all identified hazards have been evaluated
- Concludes the overall residual risk is acceptable (or provides benefit-risk justification)
- Is signed off by responsible individuals (typically quality, engineering, clinical, and regulatory representatives)

The risk management report is submitted as part of the 510(k) submission (element VI.C per the June 2023 software guidance).

### Production and Post-Production Information (Clause 10)

A plan for collecting and reviewing information about the device during production and post-market that may affect safety. This feeds back into the risk management process (e.g., complaint trends, field failures, adverse event reports, literature surveillance). The plan should specify:
- Information sources to be monitored
- Review frequency
- Criteria for triggering a risk management review
- Actions when new hazards are identified post-market

---

## 8. Software-Specific Risk Considerations

### IEC 62304 Integration

IEC 62304 clause 7 (software risk management) builds on ISO 14971 and is not a standalone process. Key integration points:
- Software hazards and hazardous situations from IEC 62304 analysis feed into the ISO 14971 RMF.
- Software risk controls (defensive programming, input validation, fail-safe states, error detection) are documented as risk control measures in the RMF.
- SOUP (third-party software components) introduce hazards from known anomalies; these must be analyzed and controlled.

### Probability Handling for Software

Because software failure probability is not typically estimable, risk analyses for software items generally:
- Assume the software failure will occur
- Focus on the consequence pathway (hazardous situation → harm)
- Assign severity of harm and estimate probability of the hazardous situation leading to harm based on system context, user behavior, and mitigating factors external to the software

---

## 9. Security Risk Integration

### Security Risk Is Not a Substitute for Safety Risk Management

Security risks (threats, vulnerabilities, exploitability) that could compromise patient safety must be **duplicated** into the ISO 14971 safety Risk Management File. Security risk is not "transferred" — both the security risk record (TIR57 / SW96) and the corresponding safety risk record (ISO 14971) must exist and be traceable.

### AAMI TIR57 / ANSI/AAMI SW96 Methodology

Security risk management mirrors the ISO 14971 process but uses a different likelihood basis:
- **Exploitability** (threat agent capability × attack vector accessibility) rather than harm probability
- **Confidentiality, integrity, and availability** impacts in addition to patient safety harm
- Assumes a threat agent will attempt exploitation; focus is on reducing exploitability and impact

ANSI/AAMI SW96:2023 is the current FDA-recognized consensus standard for security risk management (recognition November 7, 2023; verify the current recognition number live).

### When Security Risk Affects Safety

The security risk assessment must identify any security threat pathway that could result in patient harm (e.g., data integrity attack causing incorrect clinical output, ransomware disabling a treatment device). Each such pathway must appear in the ISO 14971 safety risk analysis as a hazardous situation with the threat scenario as its initiating cause, and appropriate safety risk controls must be documented.

---

## 10. Required artifacts

> The audit uses this checklist to verify that the Risk Management File is complete, covers the full process from plan through post-production, and correctly integrates security risk. Items carry the primary citation.

- [ ] **Risk management plan** — documents scope (device lifecycle stages), roles and responsibilities, risk acceptability criteria reference, and planned risk management activities. _Cite: ISO 14971:2019, Clause 4.4._
- [ ] **Risk acceptability policy and criteria** — top management policy establishing risk acceptability criteria (quantitative or qualitative); criteria documented before risk evaluation begins. _Cite: ISO 14971:2019, Clause 4.2 (2019 addition requiring top management involvement)._
- [ ] **Risk analysis — intended use and foreseeable misuse** — documented analysis of intended use, patient population, user population, environmental conditions, and reasonably foreseeable misuse scenarios that could affect safety. _Cite: ISO 14971:2019, Clause 5.2–5.3._
- [ ] **Risk analysis — hazards and hazardous situations** — complete hazard list with hazardous situations and sequences of events leading to harm for each hazard; traceable to the RMF. _Cite: ISO 14971:2019, Clauses 5.4–5.5._
- [ ] **Risk estimation** — probability and severity estimates for each hazardous situation; risk estimation methodology documented in the risk management plan. _Cite: ISO 14971:2019, Clause 5.5._
- [ ] **Risk evaluation** — each estimated risk compared to risk acceptability criteria; risks requiring control identified. _Cite: ISO 14971:2019, Clause 6._
- [ ] **Risk controls in normative priority order** — (1) inherently safe design, (2) protective measures, (3) information for safety; rationale documented when higher-priority controls are not practicable. _Cite: ISO 14971:2019, Clause 7.1._
- [ ] **Risk control implementation verification** — evidence that each risk control was implemented as planned. _Cite: ISO 14971:2019, Clause 7.4._
- [ ] **Risk control effectiveness verification** — evidence that each risk control reduces risk to an acceptable level; confirmation no new hazards were introduced. _Cite: ISO 14971:2019, Clauses 7.4–7.5._
- [ ] **Residual risk evaluation (per hazard)** — each residual risk evaluated against acceptability criteria; benefit-risk analysis where residual risk exceeds criteria after all practicable controls applied. _Cite: ISO 14971:2019, Clause 7.6._
- [ ] **Overall residual risk evaluation** — holistic judgment that the combined residual risks are acceptable considering device benefits; documented as a distinct conclusion from per-hazard evaluation. _Cite: ISO 14971:2019, Clause 8._
- [ ] **Risk management report** — pre-release summary confirming plan implementation, hazard completeness, and acceptable overall residual risk; signed by appropriate responsible individuals. _Cite: ISO 14971:2019, Clause 9._
- [ ] **Production and post-production plan** — identifies information sources, review frequency, criteria for re-entering the risk management process, and actions when new hazards are identified post-market. _Cite: ISO 14971:2019, Clause 10._
- [ ] **Security risk records (TIR57 / SW96) — duplicated into safety RMF** — security risk analysis (threats, vulnerabilities, exploitability) integrated with the safety RMF for all security threat pathways that could result in patient harm; not transferred, duplicated. _Cite: AAMI TIR57:2016(R2023); ANSI/AAMI SW96:2023 (verify current recognition number live)._

---

*End of `03-risk-management.md`*
