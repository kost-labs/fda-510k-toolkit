# Consolidated FDA 510(k) research capture (for skill implementation)

Captured from background research agents. Pair with `research-software-documentation.md` (the June 2023 software guidance detail).
Caveat: fda.gov PDFs block automated fetch; many facts corroborated via Federal Register, US Code, IMDRF/NTIA primary PDFs, and law-firm analyses. Verify exact wording against FDA PDFs before any verbatim regulatory use.

## A. 510(k) pathway, Substantial Equivalence, Predicate, Intended Use
- Three 510(k) types: Traditional (default), Special (own-device mod, no change to intended use / fundamental scientific technology; relies on design controls), Abbreviated (relies on guidance/special controls/recognized standards + declarations of conformity).
  - 510(k) programs: https://www.fda.gov/medical-devices/premarket-notification-510k/510k-submission-programs
  - Special & Abbreviated guidances both Sept 13, 2019. Special PDF https://www.fda.gov/media/116418/download ; Abbreviated PDF https://www.fda.gov/media/72646/download
- Substantial Equivalence guidance "The 510(k) Program: Evaluating Substantial Equivalence" July 28, 2014. PDF https://www.fda.gov/media/82395/download
  - Statutory SE test (21 USC 360c(i)(1)): same intended use AND (same technological characteristics OR different tech characteristics but data shows as safe/effective & no new questions of safety/effectiveness). https://www.law.cornell.edu/uscode/text/21/360c
  - SE flowchart: valid predicate? → same intended use? → same tech characteristics? → if different, new questions of S&E? → methods acceptable? → performance data demonstrate SE? NSE if intended-use mismatch / unresolved new questions / failed data.
- Predicate: legally marketed device (510(k)-cleared, pre-1976 preamendments, down-classified from PMA, or 510(k)-exempt). Cannot be a device that is not legally marketed / recalled for safety / found NSE.
  - Predicate guidance: https://www.fda.gov/medical-devices/premarket-notification-510k/how-find-and-effectively-use-predicate-devices
  - "Best Practices for Selecting a Predicate Device" PDF https://www.fda.gov/media/171838/download
- Intended Use vs Indications for Use: Indications = disease/condition + target population (FDA Form 3881). Different indications create a NEW intended use only when they affect safety/effectiveness vs predicate. New intended use → NSE.
- Procedures: 21 CFR Part 807 Subpart E (807.81 when required, 807.87 content, 807.92 summary, 807.93 statement, 807.100 SE/NSE).

## B. Refuse to Accept (RTA)
- "Refuse to Accept Policy for 510(k)s" current April 21, 2022 (supersedes Sept 13, 2019). PDF https://www.fda.gov/media/83888/download
- 15-calendar-day acceptance review → accept or RTA Hold. eSTAR auto-checks completeness.
- Acceptance checklists distinct for Traditional/Abbreviated/Special: https://www.fda.gov/medical-devices/premarket-notification-510k/acceptance-checklists-510ks
- Major checklist categories: MDUFA user fee paid; eCopy/eSTAR; product code/regulation/classification; predicate identified; Form FDA 3514 cover sheet; cover letter; Indications for Use (3881); 510(k) Summary (807.92) or Statement (807.93); Truthful & Accurate statement; Class III cert if applicable; Financial cert if clinical data; Device Description; SE comparison; Proposed Labeling; performance data (sterilization/shelf-life, biocompatibility, software docs, EMC/electrical safety, bench/animal/clinical).
- ~1/3 of 510(k)s get RTA hold at least once (single vendor stat, low confidence).

## C. SaMD / IMDRF risk categorization
- SaMD = "software intended to be used for one or more medical purposes that perform these purposes without being part of a hardware medical device" (IMDRF N10:2013). Software that DRIVES a hardware device = SiMD, NOT SaMD. FDA umbrella term: "device software functions."
- IMDRF N12FINAL:2014 risk framework. Two axes: significance of info (Treat/diagnose > Drive clinical mgmt > Inform clinical mgmt) × state of condition (Critical/Serious/Non-serious). Categories I–IV:
  - Critical: Treat/diagnose=IV, Drive=III, Inform=II
  - Serious: III / II / I
  - Non-serious: II / I / I
  - N12 PDF: https://www.imdrf.org/sites/default/files/docs/imdrf/final/technical/imdrf-tech-140918-samd-framework-risk-categorization-141013.pdf
- IMDRF category is NOT a regulatory classification; does not map 1:1 to FDA Class I/II/III. It informs rigor of clinical evaluation/documentation.
- SaMD Clinical Evaluation guidance (adopts IMDRF N41) final Dec 8, 2017. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/software-medical-device-samd-clinical-evaluation
- IMDRF SaMD docs: N10 (definitions), N12 (risk cat), N23 (QMS), N41 (clinical eval). Newer: N81FINAL:2025 (device & risk characterization), N88FINAL:2025 (GMLP).

## D. Premarket Cybersecurity
- Section 524B FD&C Act (21 USC 360n-2), added by §3305 Consolidated Appropriations Act 2023 (PL 117-328, signed Dec 29 2022), effective March 29, 2023. Applies to 510(k)/PMA/De Novo/PDP/HDE.
  - "Cyber device" (524B(c)) three-prong conjunctive: (1) includes sponsor-validated/installed software; (2) ability to connect to internet; (3) tech characteristics that could be vulnerable to cyber threats.
  - 524B(b) requirements: (b)(1) postmarket vuln monitoring plan incl coordinated vulnerability disclosure; (b)(2) design/develop/maintain processes for reasonable cybersecurity assurance + make available updates/patches (regular cycle for known unacceptable vulns, ASAP out-of-cycle for critical); (b)(3) provide SBOM (commercial, open-source, off-the-shelf); (b)(4) other reqs by regulation.
  - US Code: https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title21-section360n-2&num=0&edition=prelim
- RTA enforcement for cyber info began Oct 1, 2023 (grace period from March 29, 2023). FR 2023-06646 (March 30, 2023): https://www.govinfo.gov/content/pkg/FR-2023-03-30/pdf/2023-06646.pdf
- Cybersecurity guidance "Cybersecurity in Medical Devices: Quality System Considerations and Content of Premarket Submissions" final Sept 27, 2023; UPDATED June 27, 2025 (adds Section VII on 524B). 2023 PDF media/173984; download https://www.fda.gov/media/173984/download. Applies to ANY device with cyber risk containing software, not only "cyber devices."
- Key content elements:
  - SPDF (Secure Product Development Framework) across Total Product Lifecycle; supports 820.30 design controls.
  - Threat modeling (no mandated methodology; STRIDE/attack trees/DFDs common); whole-system end-to-end scope incl supply chain, deployment, maintenance, decommissioning.
  - Security risk management DISTINCT from safety risk (exploitability not probability; assume worst-case). Design out CISA KEV vulns. Security risk management report w/ residual risk. AAMI TIR57 for security risk.
  - Security architecture views (≥4): (a) Global System View, (b) Multi-Patient Harm View, (c) Updateability/Patchability View, (d) Security Use Case Views. Scale to complexity.
  - Security testing: requirements verification; threat mitigation testing; vulnerability testing per ANSI/ISA 62443-4-1 §9.4 (abuse/misuse, malformed input, fuzz, attack surface, vuln chaining); SCA; SAST/DAST; independent penetration testing (scope/duration/methods/findings); SBOM-based vuln analysis vs NVD.
  - Security controls: authentication, authorization, cryptography (at rest/in transit + key mgmt), code/data/execution integrity (code signing, tamper detection), confidentiality, event detection & logging/audit, resiliency & recovery, firmware/software updatability & patchability.
  - Coordinated Vulnerability Disclosure (CVD) plan tied to 524B(b)(1); cybersecurity management plan names responsible personnel, vuln sources (NVD/CISA KEV/researchers), testing schedule, patch timelines, customer comms.
  - Transparency/labeling: security controls for users, ports/interfaces/data flows, min network specs, SBOM (machine-readable), end-of-support/EOL dates, backup/restore, secure decommissioning. References MDS2.
- Common cyber RTA triggers: missing/inadequate threat model, SBOM, security risk analysis, vulnerability management plan, CVD process.

## E. SBOM (NTIA minimum elements, July 12, 2021)
- Formats (interoperable): SPDX (ISO/IEC 5962), CycloneDX (OWASP), SWID tags.
- Seven Data Fields: 1) Supplier Name, 2) Component Name, 3) Version, 4) Other Unique Identifiers (CPE/SWID/PURL), 5) Dependency Relationship, 6) Author of SBOM Data, 7) Timestamp.
- Three categories: Data Fields, Automation Support (machine-readable formats), Practices & Processes (Frequency, Depth [all transitive deps], Known Unknowns, Distribution, Access Control, Accommodation of Mistakes).
- FDA additions beyond NTIA: per-component software level of support + end-of-support/EOL date (for in-house AND third-party/OSS).
- Vuln assessment: identify all known vulns per component, cross-ref NVD + CISA KEV, provide safety/security risk assessment + compensating controls for unresolved. FDA expects reasonable assurance, not zero vulns.
- NTIA PDF: https://www.ntia.gov/sites/default/files/publications/sbom_minimum_elements_report_0.pdf (saved local: scratchpad/ntia.pdf, ntia.txt). 2025 CISA draft update exists but 2021 is operative.

## F. QMS / Design Controls (QMSR, 21 CFR 820.30, ISO 13485)
- QMSR final rule: published Feb 2, 2024 (89 FR 7496, FR Doc 2024-01709); public inspection Jan 31, 2024. EFFECTIVE/compliance Feb 2, 2026. Incorporates ISO 13485:2016 by reference; renames Part 820 to Quality Management System Regulation. QSIT withdrawn → Compliance Program 7382.850.
  - FDA QMSR: https://www.fda.gov/medical-devices/postmarket-requirements-devices/quality-management-system-regulation-qmsr
  - FR: https://www.federalregister.gov/documents/2024/02/02/2024-01709/medical-devices-quality-system-regulation-amendments
  - Retained FDA-specific: 820.1 scope, 820.3 definitions, 820.7 incorporation by reference, 820.10 (cross-ref MDR Part 803, corrections/removals 806, tracking 821, UDI 830), 820.35 records/complaints, 820.45 labeling & packaging controls.
- 21 CFR 820.30 Design Controls subsections (verbatim from eCFR): (b) planning, (c) design input, (d) design output, (e) design review [independent reviewer], (f) design verification [output meets input], (g) design validation [initial production units, actual/simulated use, user needs/intended use, INCLUDES software validation & risk analysis], (h) design transfer, (i) design changes, (j) Design History File.
  - https://www.law.cornell.edu/cfr/text/21/820.30
- DHF (820.30(j)) = design history ("how we designed it"). DMR (820.181) = manufacturing recipe ("how to build it": device specs, process specs, QA procedures, packaging/labeling, install/maintenance/servicing). DHR (820.184) = production execution evidence per lot/unit ("what happened": dates, quantities, acceptance records, label used, UDI/control numbers).
- ISO 13485:2016 Clause 7.3 Design & development (7.3.2 planning … 7.3.10 design files). DHF→"design & development file" (7.3.10); DMR→"medical device file" (4.2.3).
- Traceability: Requirements Traceability Matrix linking user needs → design inputs → outputs → verification → validation, plus hazards/risk controls (ISO 14971) → requirements → tests. Standalone traceability doc not mandated in 2023 software guidance but reviewers commonly expect an RTM. IEC 62304 requires traceability across SRS/design/architecture/tests.

## G. AI/ML (partial — expand during implementation)
- PCCP final guidance "Marketing Submission Recommendations for a Predetermined Change Control Plan for AI-Enabled Device Software Functions" Dec 2024. PDF https://www.fda.gov/media/166704/download. Pre-specify planned model modifications + methodology + impact assessment.
- AI lifecycle draft guidance Jan 6, 2025 (comments due Apr 7, 2025): "Artificial Intelligence-Enabled Device Software Functions: Lifecycle Management and Marketing Submission Recommendations."
- GMLP guiding principles (FDA/Health Canada/MHRA, 2021; IMDRF N88:2025). For a low-risk supporting ML function (example: a narrow fallback classifier behind a deterministic primary path) — proportionate treatment: algorithm description, training/test data provenance, performance validation of the classifier, failure-mode handling, but full PCCP likely not needed unless continuous learning is planned.

## TODO during implementation (not yet deeply researched)
- IEC 62304 process/deliverable detail + software safety class A/B/C + SOUP.
- ISO 14971:2019 risk management process detail + AAMI TIR57.
- IEC 62366-1 usability engineering / FDA HF guidance artifacts.
- Clinical/performance evaluation specifics for imaging post-processing.
- Labeling 21 CFR 801 specifics + electronic labeling.
- Device classification/product codes for imaging post-processing (e.g., LLZ image processing system, QIH; radiological CADe/CADx codes) + special controls.
