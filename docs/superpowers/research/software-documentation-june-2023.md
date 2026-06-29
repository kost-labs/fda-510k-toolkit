# Research capture: FDA "Content of Premarket Submissions for Device Software Functions" (June 2023)

Source: research sub-agent a24911010ed55bdc9. Use when building references/01-software-documentation.md.

## Source documents
- Landing: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/content-premarket-submissions-device-software-functions
- Guidance PDF: https://www.fda.gov/media/153781/download — issued June 14, 2023; Docket FDA-2021-D-0775; CDRH GUI00000337. Joint CDRH/CBER/CDER/OCP.
- Webinar transcript: https://www.fda.gov/media/170714/download (July 20, 2023)
- Supersedes May 2005 "Content of Premarket Submissions for Software Contained in Medical Devices."
- Transition ended Aug 14, 2023. eSTAR v4 = 2023 Documentation Level model.
- Guidance does NOT mandate a specific lifecycle model.

## Documentation Level: Basic vs Enhanced (replaced minor/moderate/major level of concern)
- ENHANCED: any submission with device software function(s) where a failure/flaw could present a hazardous situation with PROBABLE risk of DEATH or SERIOUS INJURY (to patient, user, or others), assessed PRE-mitigation (before risk controls).
- BASIC: everything else.
- Based on risks in context of intended use, reflecting the device as a whole.
- "Probable" excludes purely hypothetical (footnote 29). "Serious injury" per 21 CFR 803.3(w).
- Must consider all foreseeable hazards incl. reasonably foreseeable misuse and cybersecurity-compromise likelihood.
- ALWAYS Enhanced: blood donation TTI testing; donor/recipient compatibility; automated blood cell separator (transfusion/manufacturing); Blood Establishment Computer Software (BECS).
- GENERALLY Enhanced (rebuttable with rationale): combination-product device constituent (21 CFR 3.2(e)); Class III.
- NOT auto by class: Class II can be Basic or Enhanced; even Class III "likely" but not automatic.

## The 10 required elements (Table 1, Sections VI.A–VI.J)
1. VI.A Documentation Level Evaluation — statement of level + rationale. (Same both levels.)
2. VI.B Software Description — overview of significant features/functions/analyses/inputs/outputs/hardware platforms; for modified device cite prior submission # and highlight changes. (Same.)
3. VI.C Risk Management File — risk management PLAN + risk ASSESSMENT (tabular hazards→hazardous situations→initial risk→controls→residual→traceability) + risk management REPORT. Refer to FDA-recognized ISO 14971. (Same.)
4. VI.D Software Requirements Specification (SRS) — needs/expectations at system/subsystem level; supports traceability to RMF/SDS/architecture/testing; allows stories, use cases, mockups, control flows. (Same.)
5. VI.E System & Software Architecture Design Chart — diagrams of modules/layers/interfaces/relationships, data I/O & flow, user/external-product interactions (incl IT infra & peripherals). Appendix B has examples. (Same.)
6. VI.F Software Design Specification (SDS) — **DIFFERS BY LEVEL.** Basic: NOT in submission (keep in DHF; FDA may request). Enhanced: REQUIRED — technical design detail, shows design implements ALL SRS reqs, traces to SRS.
7. VI.G Software Development, Configuration Management, and Maintenance Practices — Basic: SUMMARY of lifecycle dev plan + summary of CM & maintenance; OR Declaration of Conformity to IEC 62304 (subclauses 5.1.1–5.1.3, 5.1.6–5.1.9, clause 6, clause 8). Enhanced: Basic PLUS complete CM & maintenance plan document(s); OR DoC to IEC 62304 incl subclause 5.1, clause 6, clause 8.
8. VI.H Software Testing (V&V) — **DIFFERS BY LEVEL.** Both: summary of unit/integration/system testing AND complete SYSTEM-level test protocol (expected/observed results, pass/fail) + system-level report. Enhanced: ADDS full UNIT and INTEGRATION level protocols + reports. FDA wants executed protocols w/ per-case pass/fail, NOT source code or raw traceability matrix.
9. VI.I Software Version History (Revision Level History) — table: date, version #, brief description of changes vs previously tested version. Start at version subject to design controls (820.30); last entry = final released w/ diff assessment vs tested. (Same.)
10. VI.J Unresolved Anomalies — table: problem description, how discovered + root cause, impact on safety/effectiveness, evaluation outcome, risk-based rationale for not fixing. References ANSI/AAMI SW91 for defect classification. (Same.)

## Key nuances
- Only TWO elements truly differ by level: SDS (VI.F) and Testing (VI.H). VI.G adds a complete CM/maintenance plan at Enhanced. Other 7 identical.
- Standalone traceability analysis document (2005) NO LONGER required; traceability evaluated via RMF + across documents.
- Harmonized w/ ANSI/AAMI/ISO 14971, ANSI/AAMI/IEC 62304, ANSI/AAMI SW91.
- VI.G allows Declaration of Conformity to FDA-recognized IEC 62304 in lieu of narrative.
- Documentation Level != IEC 62304 software safety class (assessed differently; pre- vs post-mitigation). Rough: 62304 Class A/B ~ Basic, Class C ~ Enhanced, but FDA says assess independently.
- Use FDA Recognized Consensus Standards Database for recognized editions.
