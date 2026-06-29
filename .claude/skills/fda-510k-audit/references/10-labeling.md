# Labeling

**Purpose:** Describes the 21 CFR Part 801 and Part 830 labeling requirements for device software functions, including required label elements, Unique Device Identification (UDI) for stand-alone software, cybersecurity labeling content, and electronic Instructions for Use (eIFU) constraints, and provides a checklist of required artifacts.

> Written against FDA guidance current as of 2026-06. Verify currency and any FDA consensus-standard recognition numbers against live FDA sources before relying on them.

---

## Table of Contents

1. [Governing Regulations and Guidance](#1-governing-regulations-and-guidance)
2. [510(k) Labeling Submission Requirements](#2-510k-labeling-submission-requirements)
3. [21 CFR Part 801 — Required Labeling Elements](#3-21-cfr-part-801--required-labeling-elements)
4. [Intended Use, Indications for Use, Warnings, and Limitations](#4-intended-use-indications-for-use-warnings-and-limitations)
5. [UDI for Stand-Alone Software](#5-udi-for-stand-alone-software)
6. [Cybersecurity Labeling](#6-cybersecurity-labeling)
7. [Electronic Instructions for Use (eIFU)](#7-electronic-instructions-for-use-eifu)
8. [Required artifacts](#8-required-artifacts)

---

## 1. Governing Regulations and Guidance

| Source | Status |
|--------|--------|
| **21 CFR Part 801** | FDA labeling regulations; covers general labeling requirements, intended use, adequate directions for use, UDI on the label (801.20), stand-alone software UDI display (801.50), and prescription device labeling (801.109). |
| **21 CFR Part 830** | UDI system regulation; covers UDI definitions (830.3), issuing agencies (830.20), UDI submission to GUDID (830.300), and UDI data elements. |
| **Blue Book Memo G91-1 — "Device Labeling Guidance"** | FDA foundational labeling guidance. Describes required and recommended elements for a complete device labeling package in a 510(k) submission. Verify currency at `fda.gov`. |
| **FDA Cybersecurity Premarket Guidance** | "Cybersecurity in Medical Devices: Quality System Considerations and Content of Premarket Submissions," final September 27, 2023; updated June 27, 2025 (a subsequent revision has been reported — verify the current version and date live at `fda.gov` before citing). Section on transparency and cybersecurity labeling. |

---

## 2. 510(k) Labeling Submission Requirements

A 510(k) submission must include a **complete set of proposed labeling** in final or draft form. FDA's acceptance review (RTA checklist) includes a check for proposed labeling; missing or inadequate labeling is a common RTA deficiency.

The proposed labeling package for a device software function typically includes:

- **Label(s):** The physical label affixed to the device or, for software-only devices, the label displayed at startup or accessible via menu (e.g., "About" screen)
- **Instructions for Use (IFU) / User Manual:** Complete instructions for installation, configuration, and operation
- **Quick-reference guide** (if provided): Abbreviated usage instructions
- **Service or maintenance manual** (if provided for service personnel)
- **Promotional and advertising materials** in circulation at the time of submission (if any)

All labeling must be **truthful and non-misleading**, consistent with the intended use and indications for use as cleared, and free of performance claims not supported by the submission data.

---

## 3. 21 CFR Part 801 — Required Labeling Elements

The following elements are required by 21 CFR Part 801 and must appear on the device label or in the labeling (IFU/user documentation):

| Regulatory basis | Required element |
|-----------------|-----------------|
| 21 CFR 801.1 | Name and place of business of the manufacturer, packer, or distributor |
| 21 CFR 801.4 | Intended use (determined by objective intent; must not be misleading) |
| 21 CFR 801.5 | Adequate directions for use — all conditions, purposes, and uses for which the device is intended, including directions for safe use |
| 21 CFR 801.15 | Labeling prominence — required statements must appear prominently, in English, and be legible under the conditions of customary handling |
| 21 CFR 801.18 | Dates expressed in YYYY-MM-DD format (or equivalent unambiguous format) |
| 21 CFR 801.20 | UDI on the device label (see Section 5 for stand-alone software) |
| 21 CFR 801.109 | For prescription devices: "Caution: Federal law restricts this device to sale by or on the order of a [licensed practitioner]" ("Rx only") statement; adequate directions for use may be directed to the practitioner rather than the lay user |

> **Adequate directions for use:** For prescription devices used by healthcare professionals (21 CFR 801.109 exemption), adequate directions for use need not be written for lay use. However, the IFU must be comprehensive for the intended professional user population.

---

## 4. Intended Use, Indications for Use, Warnings, and Limitations

### Intended use statement

The intended use statement on the label must be consistent with:
- The intended use statement on FDA Form 3881 (Indications for Use)
- The intended use as determined from the objective intent of the labeling (21 CFR 801.4)
- The intended use as evaluated for substantial equivalence in the 510(k)

Any labeling claim that implies a new intended use — beyond what was cleared — constitutes misbranding and may trigger a new 510(k) obligation.

### Indications for Use

Indications for use provide clinical specificity within the broader intended use: the disease or condition, the target patient population (age range, sex, clinical setting), and any relevant diagnostic or procedural context. These must match FDA Form 3881 exactly.

### Warnings and contraindications

The IFU must include:
- **Warnings** — situations where use of the device could result in serious harm; must describe the nature of the risk and the action to be taken to avoid it
- **Contraindications** — patient conditions, clinical situations, or use environments where the device must not be used
- **Precautions** — situations where special care is required

Warnings for device software functions commonly address:
- Conditions under which the algorithm output may be unreliable (image quality below threshold, patient populations outside the trained/tested range, equipment types not included in validation)
- Situations where algorithmic output must not substitute for independent clinical judgment
- Cybersecurity-related warnings (e.g., the device should not be used on unsecured networks)

### Limitations

Limitations describe boundaries of the device's validated performance and intended use that are not absolute contraindications but that users must understand to use the device safely:
- Patient population limitations (age range, clinical condition boundaries)
- Technical limitations (image modality, equipment requirements, minimum image quality parameters)
- Performance limitations (sensitivity/specificity characteristics, known failure modes)
- Geographic or regulatory scope limitations if applicable

---

## 5. UDI for Stand-Alone Software

### Regulatory basis

21 CFR 820.20 and 21 CFR Part 830 require UDI on device labels. For **stand-alone software** (software-only devices not supplied in physical packaging), 21 CFR 801.50 governs UDI conveyance.

### 21 CFR 801.50 — Stand-alone software UDI display

For stand-alone software not in packaged form:
- The UDI (device identifier and production identifier) must be **displayed in plain text** at software startup **AND/OR** accessible via a menu (e.g., an "About" screen)
- The production identifier conveys the software version in the manner it is provided in labeling (e.g., version number displayed in the "About" screen)
- If the software is provided in physical form (disc, USB), the UDI must also appear on the physical container label per the standard UDI label requirements

### GUDID submission

The Device Identifier (DI) portion of the UDI must be submitted to the FDA Global Unique Device Identification Database (GUDID) via the AccessGUDID portal or direct submission. GUDID submission is required for all devices except those that are Class I and exempt from UDI. Verify the submission timeline and exemptions under 21 CFR 830.300.

### UDI data elements required on the label (21 CFR 830)

- Device Identifier (DI): identifies the specific version or model of the device as labeled and packaged
- Production Identifier (PI): identifies the specific production run; for software, the PI typically conveys the software version

> **UDI issuing agencies:** FDA recognizes specific UDI issuing agencies (GS1, HIBCC, ICCBBA, and others) under 21 CFR 830.20. The DI must be issued by an FDA-recognized agency. Verify the current list of recognized agencies live at `fda.gov`.

---

## 6. Cybersecurity Labeling

For devices that are **cyber devices** under FD&C Act §524B(c) (the three-prong conjunctive test: includes software validated by the sponsor + ability to connect to the internet + characteristics that could be vulnerable to cyber threats), the labeling must include cybersecurity information sufficient for users to deploy and maintain the device securely.

Even for devices that do not meet all three prongs of the cyber-device test, if the device contains software and presents cybersecurity risk, cybersecurity transparency in labeling is expected per FDA premarket cybersecurity guidance (verify the current version of the guidance live at `fda.gov`).

### Required cybersecurity labeling content

| Element | Description |
|---------|------------|
| **Minimum networking requirements** | Minimum technical requirements for the network environment in which the device may be securely operated (network architecture, isolation requirements, firewall/VPN requirements, bandwidth, latency) |
| **Supported encryption and security protocols** | Communications protocols in use; encryption standards for data at rest and in transit; key management responsibilities |
| **Secure deployment and servicing instructions** | Steps required to deploy the device securely; hardening instructions; account and credential management; instructions for secure remote access (if supported) |
| **Incident response instructions for users** | What the user should do if a cybersecurity incident is suspected (isolation, notification contacts, escalation path, reporting obligations) |
| **SBOM availability** | Statement that a machine-readable Software Bill of Materials (SBOM) is available and the means by which users (or authorized parties such as healthcare organizations) may obtain it; SBOM need not be embedded in end-user labeling but its availability must be disclosed |
| **End-of-support / End-of-Life (EOL) information** | The date or lifecycle policy through which the manufacturer commits to providing cybersecurity updates and patches; what happens at EOL (migration path, risk transfer process, recommendations) |

> **Reference:** FDA premarket cybersecurity guidance (final September 27, 2023; updated June 27, 2025; verify currency). MDS2 (Manufacturer Disclosure Statement for Medical Device Security) is commonly referenced as a companion document for communicating security capabilities to healthcare organizations; it is not required labeling but is expected practice for complex devices.

---

## 7. Electronic Instructions for Use (eIFU)

Electronic IFU (eIFU) allows manufacturers to provide required labeling information in electronic form (e.g., web-hosted PDF, in-application help system) rather than printed paper insert, subject to regulatory authorization.

### Current regulatory framework for eIFU

The authority for eIFU rests on **FD&C Act 502(f)(1)** (adequate directions for use) as interpreted through FDA guidance and MDUFMA §206. There is **no finalized general eIFU regulation under 21 CFR** applicable to all medical devices.

> **Common error:** 21 CFR 801.128 is sometimes cited as an eIFU regulation. It is **not** — 21 CFR 801.128 pertains to Strategic National Stockpile (SNS) labeling, not electronic labeling for medical devices. Do not cite 801.128 as authorization for eIFU.

### Constraints on eIFU

Current FDA guidance (verify the latest guidance at `fda.gov`) limits electronic labeling to specific conditions:
- Primarily applicable to **prescription devices** and **IVDs** used by health care professionals (not lay users) under the MDUFMA §206 framework
- A **physical copy of the IFU must be available upon request** at no charge; labeling claiming eIFU availability must include instructions for obtaining a physical copy
- The electronic IFU must be readily accessible to the user at the point of use; it cannot require specialized credentials or equipment unavailable to the intended user

### Practical approach for software-only devices

For software-only devices:
- In-application help and user documentation accessible from within the software interface may supplement the IFU
- A paper or printable IFU should still be provided (or available upon request) unless eIFU conditions are met and documented
- Any eIFU reliance must be disclosed and justified in the labeling section of the 510(k) submission

---

## 8. Required artifacts

> The audit uses this checklist to verify that labeling documentation is complete, covers all required 21 CFR Part 801 elements, addresses UDI for stand-alone software, and includes cybersecurity labeling content appropriate to the device's cyber-device status. Items carry the primary citation.

- [ ] **Final-draft labeling package** — complete proposed labeling in final or substantially final form including label, IFU/user manual, and any service manual; consistent with the intended use and indications submitted. _Cite: 21 CFR Part 801; Blue Book Memo G91-1._
- [ ] **Intended use and indications for use on the label and IFU** — consistent with FDA Form 3881 and the 510(k) SE comparison; no claims that imply a different or expanded intended use. _Cite: 21 CFR 801.4; 21 CFR Part 807 Subpart E._
- [ ] **Warnings and contraindications** — documented in IFU; cover conditions where output may be unreliable, patient/clinical situations where device must not be used, and any cybersecurity-related warnings. _Cite: 21 CFR 801.5; Blue Book Memo G91-1._
- [ ] **Limitations** — documented in IFU; cover validated patient population, equipment requirements, image quality parameters, and known performance limitations. _Cite: 21 CFR 801.5; Blue Book Memo G91-1._
- [ ] **21 CFR Part 801 required elements on the label** — name and place of business (801.1); adequate directions for use (801.5); prominence and English legibility (801.15); date formatting YYYY-MM-DD (801.18); "Rx only" statement if prescription device (801.109). _Cite: 21 CFR Part 801._
- [ ] **UDI — stand-alone software display (21 CFR 801.50)** — UDI displayed in plain text at software startup AND/OR accessible via menu (e.g., "About" screen); production identifier conveys software version; physical label UDI if software is distributed in physical form. _Cite: 21 CFR 801.20; 21 CFR 801.50; 21 CFR Part 830._
- [ ] **GUDID submission** — Device Identifier (DI) submitted to GUDID via AccessGUDID; DI issued by an FDA-recognized issuing agency; GUDID record complete with required UDI data elements. _Cite: 21 CFR 830.300; 21 CFR 830.20._
- [ ] **Cybersecurity labeling — minimum networking requirements** — documents minimum technical requirements for the network environment (architecture, isolation, firewall, VPN, bandwidth/latency) required for secure device operation. _Cite: FDA premarket cybersecurity guidance (final Sep 27, 2023; updated Jun 27, 2025 — verify currency at fda.gov)._
- [ ] **Cybersecurity labeling — secure deployment and servicing instructions** — hardening instructions; account and credential management; secure remote access instructions (if applicable); update and patch deployment instructions. _Cite: FDA premarket cybersecurity guidance (verify currency)._
- [ ] **Cybersecurity labeling — incident response instructions** — instructions for users to respond to a suspected cybersecurity incident; isolation, notification contacts, and escalation path documented. _Cite: FDA premarket cybersecurity guidance (verify currency)._
- [ ] **Cybersecurity labeling — SBOM availability disclosure** — statement that a machine-readable SBOM is available and how authorized parties may obtain it. _Cite: FD&C Act §524B(b)(3); FDA premarket cybersecurity guidance (verify currency)._
- [ ] **Cybersecurity labeling — end-of-support / EOL dates** — date or lifecycle policy through which cybersecurity updates and patches will be provided; EOL migration path or risk transfer process described. _Cite: FDA premarket cybersecurity guidance (verify currency)._
- [ ] **eIFU authorization and constraints** — if electronic-only IFU is used, documented authorization basis (FD&C Act 502(f)(1) / MDUFMA §206), confirmation that a physical copy is available upon request, and confirmation that electronic access is practical at the point of use for the intended user. _Cite: FD&C Act §502(f)(1); FDA eIFU guidance (verify current version and applicability at fda.gov)._

---

*End of `10-labeling.md`*
