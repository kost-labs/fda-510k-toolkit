# Consolidated FDA research capture, part 2 (standards, HF, labeling, classification, AI/ML)

Companion to research-consolidated.md and research-software-documentation.md. For skill reference files.
Caveat: FDA recognition NUMBERS for standards must be looked up live at https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfstandards/search.cfm — secondary sources unreliable on these.

## H. DEVICE CLASSIFICATION / PRODUCT CODES (worked example: imaging post-processing software)
- 21 CFR 892.2050 "Medical image management and processing system" (renamed from PACS by 86 FR 20284, Apr 19 2021; orig 63 FR 23387 Apr 29 1998). Class II, special controls = voluntary consensus standards DICOM, JPEG, SMPTE Test Pattern. 510(k), NOT exempt. Reviewed by Office of Radiological Health.
  - eCFR: https://www.ecfr.gov/current/title-21/chapter-I/subchapter-H/part-892/subpart-B/section-892.2050
  - Identification covers "advanced or complex image processing… image segmentation, multimodality image registration, 3D visualization… semi-automated measurements or time-series measurements." → e.g. an MRI contrast-enhancement / time-series post-processing function fits here.
- Product codes under 892.2050:
  - LLZ "system, image processing, radiological" (classic radiological PACS/image-processing). Class II, 510(k), Radiology.
  - QIH "automated radiological image processing software" — "Software implementing artificial intelligence including NONADAPTIVE machine learning… Adaptive AI algorithms NOT within scope." → a static (nonadaptive) supporting classifier likely fits QIH.
  - QKB radiation-therapy image processing; NFJ ophthalmic; PGY diagnostic radiology display; NWE/OEB/OMJ CAD codes; PZO vascular viz; QQE otologic.
- Adjacent AI regulations (own special controls, NOT 892.2050):
  - 892.2080 CADt triage/notification (QFM). 892.2090 CADe/CADx detection/diagnosis (QDQ, QBS). 892.2060 CADx (POK).
- LMB = image STORAGE device under 892.2010, Class I, 510(k)-EXEMPT (not a processing code).
- DB lookup: classification.cfm?id=<CODE> ; classification.cfm?RegulationNumber=892.2050&start_search=1
- Imaging guidance: "Display Devices for Diagnostic Radiology" (Sep 28 2022) media/95527; "Computer-Assisted Detection Devices… 510(k)" (Sep 28 2022) media/77635; "Clinical Performance Assessment… CADe" (Sep 28 2022) media/77642. Display devices ~Basic doc level; CADe ~Basic.

## I. IEC 62304 (software lifecycle)
- IEC 62304:2006 + AMD1:2015 (consolidated CSV). FDA-recognized consensus standard (recognition # verify live). DoC cites version-specific rec #.
- Software safety classes (clause 4.3): A = no injury possible; B = non-serious injury possible; C = death/serious injury possible. AMD1:2015 changed basis from severity-alone to RISK of harm, allowing EXTERNAL risk controls (hardware/procedural) to lower class. Keeps 100%-software-failure assumption but separates from probability of harm. AMD1 made system testing (5.7) mandatory for Class A.
- Clause 5 development: 5.1 planning (A,B,C → Software Development Plan), 5.2 requirements analysis (A,B,C → SRS), 5.3 architectural design (B,C only → Architecture; identify SOUP), 5.4 detailed design (5.4.1 units B+C; 5.4.2/3/4 full detailed design+verify C only → SDS), 5.5 unit implementation & verification (5.5.1 all; documented unit verification B+C), 5.6 integration & integration testing (B,C → Integration Test Plan/Reports), 5.7 system testing (A,B,C → System Test Plan/Reports), 5.8 release (A,B,C → release docs + known anomalies list).
- Supporting (all classes, scaled): clause 6 maintenance, clause 7 software risk management (extends ISO 14971), clause 8 configuration management (incl SOUP 8.1.2), clause 9 problem resolution (maps to CAPA).
- SOUP = software not developed for the device or lacking adequate dev records (OS, OSS libs, COTS). Track in SOUP list: 8.1.2 title/manufacturer/version (all); 5.3.3 functional/perf requirements (B,C); 5.3.4 required hardware/software (B,C); 5.3.6(c) architecture supports SOUP (B,C); 7.1.2(c) failure modes + 7.1.3 published anomaly lists (B,C).
- FDA June 2023 software guidance allows Declaration of Conformity to IEC 62304 (subclauses 5.1, clause 6, clause 8 etc.) in lieu of narrative dev/CM/maintenance docs.

## J. ISO 14971:2019 + TIR57/SW96 (risk management)
- ISO 14971:2019 (3rd ed) FDA-recognized ~Jan 14 2020; conformity to 2007 accepted until Dec 25 2022. Companion guidance ISO/TR 24971:2020.
- Process clauses 4–10: Cl4 general + risk management PLAN + Risk Management File; top management defines POLICY for risk acceptability criteria (2019 addition). Cl5 risk analysis (intended use + foreseeable misuse; safety characteristics; hazards & hazardous situations; risk estimation = P(harm)×severity). Cl6 risk evaluation vs criteria. Cl7 risk control — NORMATIVE PRIORITY ORDER: (a) inherently safe design, (b) protective measures in device/manufacturing, (c) information for safety/training (least preferred, not a substitute). Verify implementation + effectiveness; residual risk; check no new hazards introduced; completeness. Cl8 overall residual risk evaluation (separate judgment + benefit-risk). Cl9 risk management review → Risk Management Report before release. Cl10 production & post-production info feedback.
- Risk Management File (RMF) = master traceable compilation.
- FMEA NOT mandated (technique-agnostic); FMEA is bottom-up, FTA top-down; component FMEA alone ≠ a 14971 risk analysis (maps component failure not patient harm). Software: probability not estimable → assume failure occurs (IEC 62304 4.3(a) 100%), focus on severity + design mitigations. IEC 62304 cl7 builds on 14971.
- Security risk: AAMI TIR57:2016(R2023) mirrors 14971 structure for SECURITY (threats/vulnerabilities/exploitability, not harm-probability alone; includes effectiveness + data/systems security). ANSI/AAMI SW96:2023 = first full consensus STANDARD for security risk management, FDA-recognized Nov 7 2023; TIR57/TIR97 now supplementary. Security risk affecting safety is DUPLICATED into the 14971 safety RMF, not transferred.

## K. IEC 62366-1 + FDA Human Factors (usability)
- IEC 62366-1:2015 + AMD1:2020 (consolidated Ed 1.1). US: ANSI/AAMI/IEC 62366-1:2015/(R)2021+AMD1:2020. FDA-recognized (number verify live). IEC/TR 62366-2:2016 = guidance TR, NOT for conformity.
- Usability Engineering File (UEF) = master output. Process: use specification (indication/population/users/environment/operating principle) → identify UI characteristics related to safety & use errors → hazards/hazardous situations → hazard-related use scenarios → select for summative → UI specification → UI evaluation plan → formative evaluation(s) → summative evaluation.
- Formative = exploratory, iterative during dev, find/fix usability problems, no fixed N. Summative (validation) = end-of-dev, objective evidence UI can be used safely, all critical tasks, representative users, realistic conditions.
- FDA HF guidance: "Applying Human Factors and Usability Engineering to Medical Devices" final Feb 3 2016. "Content of Human Factors Information in Medical Device Marketing Submissions" draft Dec 9 2022 → FINAL May 29 2026, effective Aug 1 2026.
- Critical task = if performed incorrectly/not at all, would/could cause serious harm. Identified via task analysis + Use-Related Risk Analysis (URRA). Severity-focused.
- Content guidance 3 categories: Cat1 = mod, no UI/user/use/environment/training/labeling change → summary only; Cat2 = new device WITHOUT critical tasks (or mod not affecting critical tasks) → abbreviated HFE/UE report, NO validation testing; Cat3 = new device WITH critical tasks (or mod adding/impacting them) → comprehensive report w/ summative validation. 2026 final adds "Decision Point D": simple UI w/ critical tasks but safe-use history may avoid validation w/ rationale.
- Use errors identified via UE feed into ISO 14971. 62366-1 covers only use-error aspect of foreseeable misuse.
- PROPORTIONATE for low-risk/simple-UI SaMD (example): use specification + URRA (does any critical task exist?) + rationale = baseline; escalate to formative/summative only as critical-task risk & UI complexity rise.

## L. AI/ML (GMLP + PCCP) — proportionate to narrow nonadaptive fallback classifier
- GMLP "Good Machine Learning Practice… Guiding Principles" (FDA/Health Canada/MHRA, Oct 27 2021), 10 principles (non-binding best practice): 1 multidisciplinary expertise across TPLC; 2 good software engineering & security; 3 representative data; 4 train/test independence; 5 reference datasets best methods; 6 model design tailored to data + intended use; 7 focus on human-AI team performance; 8 testing under clinically relevant conditions; 9 clear essential info to users; 10 monitor deployed models + manage re-training risk. IMDRF N88:2025 GMLP.
- PCCP (VOLUNTARY): "Marketing Submission Recommendations for a PCCP for AI-Enabled Device Software Functions" final Dec 2024 (FR Dec 4 2024), media/166704. Statutory basis FD&C Act 515C (21 USC 360e-4), added by FDORA §3308. 3 components: (1) Description of Modifications (specific planned changes + frequency + auto/manual safeguards), (2) Modification Protocol (data management, re-training, performance eval/V&V, update & user-comms procedures, bias mitigation, ground-truth/reference standard), (3) Impact Assessment (benefits/risks + mitigations). Lets pre-authorized changes avoid new 510(k). Separate broader all-device PCCP draft Aug 2024.
- AI lifecycle draft "AI-Enabled Device Software Functions: Lifecycle Management and Marketing Submission Recommendations" Jan 6/7 2025, media/184856, comments due Apr 7 2025. Covers device description/UI/labeling/risk/data mgmt/model description/validation/performance monitoring/cybersecurity/transparency/bias across TPLC.
- Proportionality for a low-risk supporting ML function (example: a nonadaptive fallback classifier behind a deterministic primary path, non-diagnostic): MUST = GMLP #2 (eng/security/version control), #3+#4 (representative test data across scanners/vendors/protocols/naming + train/test independence), #8 (documented classification performance: accuracy/precision/recall/confusion), #7+#9 (document fallback + deterministic/human oversight as risk control; user info), #10 (lightweight misclassification monitoring). OPTIONAL/disproportionate = PCCP (only if pre-authorizing future model changes), full clinical reader studies, demographic bias studies (proportionate analogue = technical-strata representativeness, not patient demographics). Note QIH product code requires NONADAPTIVE ML (adaptive excluded) — aligns with a static classifier.

## M. Labeling (21 CFR 801/830) + cybersecurity labeling
- 21 CFR Part 801: 801.1 name/place of business; 801.4 intended use (objective intent); 801.5 adequate directions for use; 801.15 prominence/English; 801.109 prescription device "Rx only" exemption; 801.18 dates YYYY-MM-DD; 801.20 UDI on label.
- Stand-alone software UDI (801.50): plain-text UDI displayed at startup AND/OR via menu (e.g., "About"); software not in packaged form conveys version in production identifier. Part 830 = UDI system + GUDID (830.300 submission; 830.20 issuing agency/ISO standards).
- eIFU CORRECTION: 801.128 is NOT eLabeling (it's Strategic National Stockpile). eIFU authority = FD&C Act 502(f)(1) per MDUFMA §206 + FDA guidance G03-1, limited to prescription devices/IVDs used by health care professionals. No general device-eIFU CFR rule finalized.
- 510(k) labeling section: final-draft labels, labeling, package inserts, IFU, service manuals, promo materials. Include intended use + indications + warnings/contraindications/limitations. Foundational: Blue Book Memo G91-1 "Device Labeling Guidance."
- Cybersecurity labeling (per cyber guidance): infrastructure/min networking requirements, supported encryption, secure deployment/servicing instructions, incident-response instructions for users, SBOM (machine-readable), end-of-support/EOL dates. References MDS2.

## N. Cybersecurity postmarket-planning detail (supplements section D in part 1)
- 524B(b)(1) PLAN = Cybersecurity Management Plan: responsible personnel; vuln monitoring sources/methods/frequency (researchers, NIST NVD, third-party mfrs); address CISA KEV vulns; periodic security testing; patch dev/release timeline w/ justification; update processes; patching capability (delivery rate); CVD process; customer-comms method.
- Patch cadence: 524B(b)(2)(A) known unacceptable vulns on reasonably-justified REGULAR cycle; (b)(2)(B) critical vulns causing uncontrolled risk ASAP OUT-OF-CYCLE.
- FDA wants submission to contain OUTPUTS (risk mgmt report, threat model, cyber risk assessment, SBOM), not the SOPs themselves.
- Premarket cyber guidance defers postmarket detail to "Postmarket Management of Cybersecurity in Medical Devices" (Dec 28 2016). NOTE: ISO/IEC 29147 & 30111 are NOT cited by number in current FDA premarket guidance (industry-standard CVD refs, not FDA-cited there).
- Currency: premarket cyber guidance lineage Sept 27 2023 → June 27 2025 → (a Feb 3 2026 revision was reported by one agent, media/119933; treat 2025/2026 versioning as needing live confirmation). SBOM media also cited as media/119933 — verify exact media IDs live.
- End-of-support labeling + pre-established risk-transfer process; design for patchability (storage/processing headroom), modular design to swap EOL third-party components, source-code escrow where applicable.

## Cross-cutting currency flags for reference files
- QMSR effective Feb 2, 2026 (820 → incorporates ISO 13485:2016).
- Cyber premarket guidance has been revised multiple times (2023/2025/2026) — pin a version + date in the reference file and note the live landing page.
- HF Content guidance final May 29 2026 (effective Aug 1 2026).
- All standard FDA recognition numbers: look up live; do not hardcode.
