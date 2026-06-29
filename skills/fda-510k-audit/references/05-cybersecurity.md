# Cybersecurity

**Purpose:** Describes the FDA cybersecurity requirements for device software submissions, including the cyber-device determination, Secure Product Development Framework, threat model, SBOM, security testing, and the §524B(b)(1) post-market vulnerability management plan with coordinated vulnerability disclosure.

> Written against FDA guidance current as of 2026-06. Verify currency and any FDA consensus-standard recognition numbers against live FDA sources before relying on them.

---

## Table of Contents

1. [Statutory and Guidance Foundation](#1-statutory-and-guidance-foundation)
2. [Cyber-Device Determination (§524B(c))](#2-cyber-device-determination-524bc)
3. [Secure Product Development Framework (SPDF)](#3-secure-product-development-framework-spdf)
4. [Threat Model](#4-threat-model)
5. [Security Risk Assessment](#5-security-risk-assessment)
6. [Software Bill of Materials (SBOM)](#6-software-bill-of-materials-sbom)
7. [Security Architecture Views](#7-security-architecture-views)
8. [Security Testing](#8-security-testing)
9. [Security Controls](#9-security-controls)
10. [Post-Market Cybersecurity Plan and CVD (§524B(b)(1))](#10-post-market-cybersecurity-plan-and-cvd-524bb1)
11. [Patch Cadence (§524B(b)(2))](#11-patch-cadence-524bb2)
12. [Required artifacts](#12-required-artifacts)

---

## 1. Statutory and Guidance Foundation

### Statute

**FD&C Act §524B** (21 USC 360n-2), added by Section 3305 of the Consolidated Appropriations Act, 2023 (Pub. L. 117-328, signed December 29, 2022). Effective March 29, 2023. Applies to 510(k), PMA, De Novo, PDP, and HDE submissions.

- RTA enforcement for cybersecurity information in cyber-device submissions began **October 1, 2023** (grace period from March 29, 2023).
- Statutory text: `uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title21-section360n-2`

### Primary Guidance

**"Cybersecurity in Medical Devices: Quality System Considerations and Content of Premarket Submissions"**, FDA, final September 27, 2023; updated June 27, 2025.

> **Currency note:** This guidance has been revised multiple times (2023, 2025, and potentially 2026). Always confirm the current version, date, and media identifier at `fda.gov/regulatory-information/search-fda-guidance-documents` before citing in a submission. The 2023 version PDF is available at `fda.gov/media/173984/download`. Treat any version or media identifier from secondary sources as a starting point requiring live verification.

The guidance applies to **any device that contains software and presents cybersecurity risk** — not only to "cyber devices" meeting all three §524B(c) prongs. The §524B statutory requirements apply specifically to cyber devices, but the guidance's broader Secure Product Development Framework and security design principles apply more broadly.

---

## 2. Cyber-Device Determination (§524B(c))

### The Three-Prong Conjunctive Test

A device is a **"cyber device"** — subject to the full §524B(b) cybersecurity submission requirements — only if it meets **all three prongs simultaneously**:

| Prong | Requirement |
|-------|------------|
| **1. Software** | The device includes software that is validated, installed, or authorized by the sponsor/applicant |
| **2. Internet connectivity** | The device has the ability to connect to the internet |
| **3. Vulnerability** | The device has technological characteristics that could make it vulnerable to cybersecurity threats |

The test is **conjunctive**: all three must be satisfied. A device with software but no internet connectivity is not a cyber device under §524B(c), though it may still carry cybersecurity obligations under the broader FDA premarket cybersecurity guidance if it has any network or data interface risk.

### Prong Analysis Notes

- **Prong 1:** Virtually any modern software-containing device satisfies this prong.
- **Prong 2:** Any device with a wired or wireless network interface, cloud connectivity, or web-based component satisfies this prong. The ability to connect need not require active connection at all times.
- **Prong 3:** A networked device with any data interface or communication capability almost always satisfies this prong; the threshold is the existence of characteristics that **could** be vulnerable — not demonstrated exploitation.

### If the Device Is Not a Cyber Device

Even non-cyber-devices with software and any data interface should address cybersecurity risks under the broader FDA guidance framework. The §524B statutory requirements (SBOM, CVD plan, patch processes) do not apply as a matter of law, but FDA expects security-relevant documentation proportionate to the risk presented.

---

## 3. Secure Product Development Framework (SPDF)

The FDA guidance requires that cyber devices be designed, developed, and maintained through a **Secure Product Development Framework (SPDF)** spanning the Total Product Lifecycle (TPLC) — from initial design through post-market support and decommissioning.

The SPDF encompasses:
- **Security by design:** Security requirements defined at the requirements stage alongside safety and functional requirements
- **Threat modeling:** Performed early in design and updated as the architecture evolves
- **Security risk management:** Integrated with (but distinct from) ISO 14971 safety risk management
- **Security testing:** Performed throughout development and before submission
- **Post-market vulnerability monitoring:** Continuous, with defined processes for patching and disclosure
- **Decommissioning:** Secure end-of-life processes that prevent unauthorized data retention or access

The SPDF supports 21 CFR 820.30 / QMSR design controls by ensuring security requirements are design inputs, security testing is design verification and validation, and security residual risks are evaluated before release.

---

## 4. Threat Model

### Purpose

The threat model identifies assets, threat agents, attack surfaces, attack vectors, and potential threat scenarios to guide security risk assessment and security architecture decisions.

### Scope

The threat model must cover the **whole system end-to-end**, including:
- The device itself (hardware, firmware, software)
- Communication interfaces and data flows (wired, wireless, network, cloud)
- External systems and IT infrastructure the device interacts with
- Supply chain (third-party components, manufacturing systems)
- Deployment environment (hospital network, home use, hybrid)
- Maintenance and servicing pathways
- Decommissioning

### Methodology

FDA does not mandate a specific threat modeling methodology. Common industry approaches include:
- **STRIDE** (Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege)
- **Attack trees** — hierarchical diagrams of attack paths
- **Data flow diagrams (DFDs)** — scope the attack surface and trust boundaries

The choice of methodology should be documented and justified in context of the device's complexity and risk profile.

### Content

A complete threat model for submission typically includes:
- Asset inventory (data assets, device functions, communication channels)
- Trust boundary identification
- Enumerated threat scenarios per asset and boundary
- Identified attack surface (entry points and interfaces accessible to threat agents)
- Linkage to security risk assessment

---

## 5. Security Risk Assessment

### Distinction from Safety Risk Management

Security risk management is **distinct** from ISO 14971 safety risk management in its likelihood basis:
- **Safety risk:** Uses probability of a hazardous situation leading to harm (P1 × P2 × Severity under ISO 14971).
- **Security risk:** Uses **exploitability** — the ease with which a threat agent can exploit a vulnerability — combined with impact (confidentiality, integrity, availability, patient safety harm). The assumed threat agent is adversarial; the question is whether the attack vector is accessible and the vulnerability exploitable, not statistical probability.

For security risks that could result in patient harm, the security risk record must be **duplicated into the ISO 14971 safety Risk Management File** (not transferred — both records must exist). See `03-risk-management.md`, Section 9.

### Known Exploited Vulnerabilities

FDA expects that design-out or effective mitigation of vulnerabilities listed in the **CISA Known Exploited Vulnerabilities (KEV) catalog** (`cisa.gov/known-exploited-vulnerabilities-catalog`) be addressed before submission. Unresolved KEV vulnerabilities require documented compensating controls and a remediation plan.

### Security Risk Management Report

The submission must include a security risk management report (analogous to the ISO 14971 risk management report) documenting:
- The threat model scope and methodology
- Security risks identified
- Security controls implemented
- Residual security risks and their acceptability
- Linkage to safety risk management for harm-impacting threats

---

## 6. Software Bill of Materials (SBOM)

### Statutory Basis

FD&C Act §524B(b)(3) requires that a cyber-device submission include an SBOM for commercial, open-source, and off-the-shelf software components.

### NTIA Minimum Elements (July 2021)

The SBOM must, at minimum, contain the **seven data fields** defined in NTIA "The Minimum Elements for a Software Bill of Materials" (July 12, 2021):

| Field | Description |
|-------|-------------|
| **1. Supplier Name** | Name of the entity that creates, defines, and identifies the component |
| **2. Component Name** | Designation assigned to a unit of software defined by the original supplier |
| **3. Version of the Component** | Identifier used by the supplier to specify a change in the component |
| **4. Other Unique Identifiers** | Other identifiers used to identify a component, or to identify related data (e.g., CPE, SWID, PURL) |
| **5. Dependency Relationship** | Characterizing the relationship that an upstream component X is included in software Y |
| **6. Author of SBOM Data** | The name of the entity that creates the SBOM data for this component |
| **7. Timestamp** | Record of the date and time of the SBOM data assembly |

NTIA PDF: `ntia.gov/sites/default/files/publications/sbom_minimum_elements_report_0.pdf`

### FDA Additions Beyond NTIA Minimum Elements

FDA's premarket cybersecurity guidance adds requirements beyond the NTIA seven fields:

| Addition | Description |
|----------|-------------|
| **Software level of support** | Per-component indication of the level of ongoing support provided by the supplier or maintainer |
| **End-of-support / End-of-Life (EOL) date** | The date after which the supplier will no longer provide security updates for the component; applies to both in-house developed and third-party/open-source components |

### Formats

The SBOM must be in a **machine-readable** format. FDA-accepted formats include:

| Format | Standard |
|--------|----------|
| **SPDX** | ISO/IEC 5962 (Software Package Data Exchange) |
| **CycloneDX** | OWASP CycloneDX standard |
| **SWID tags** | ISO/IEC 19770-2 Software Identification tags |

A human-readable summary may accompany the machine-readable SBOM but does not substitute for it.

### SBOM Depth and Transitive Dependencies

The NTIA minimum elements include Practices & Processes requirements specifying that the SBOM covers **all transitive dependencies** (the full dependency graph, not only direct dependencies). Known Unknowns (components that could not be enumerated) must be documented.

### SBOM Vulnerability Analysis

The submission must include a vulnerability assessment based on the SBOM:
- Cross-reference each component against the **NIST National Vulnerability Database (NVD)** (`nvd.nist.gov`) and the **CISA KEV catalog**
- Provide a safety and security risk assessment for each identified known vulnerability
- Document compensating controls for unresolved vulnerabilities
- FDA expects reasonable assurance that vulnerabilities are known and managed — not zero known vulnerabilities as a precondition for clearance

---

## 7. Security Architecture Views

FDA's premarket cybersecurity guidance requires **at least four security architecture views**, scaled to the device's complexity and connectivity:

| View | Content |
|------|---------|
| **Global System View** | The full system architecture showing all hardware, software, communication links, external systems, and trust boundaries; depicts the device's place in the broader care ecosystem |
| **Multi-Patient Harm View** | Depicts scenarios in which a single attack on one device or system component could affect multiple patients simultaneously (e.g., a fleet-wide vulnerability exploited at scale) |
| **Updateability and Patchability View** | Shows how software updates and security patches are delivered to the device, authenticated, applied, and verified; includes the update mechanism's security controls |
| **Security Use Case Views** | Specific use-case diagrams illustrating how security controls are applied in key operational scenarios (e.g., authentication flow, encrypted data transfer, access control enforcement) |

The number and depth of views should be proportionate to the device's connectivity, deployment environment, and risk profile. A simple device with limited connectivity may satisfy the requirement with concise views; a complex connected platform will require more extensive documentation.

---

## 8. Security Testing

FDA expects the submission to include the **results** of security testing — not the testing SOPs themselves. Testing must cover:

### Static and Dynamic Analysis

- **SAST (Static Application Security Testing):** Source code or binary analysis to identify known vulnerability patterns, insecure coding practices, and code quality issues without executing the software.
- **DAST (Dynamic Application Security Testing):** Testing the running application to identify vulnerabilities exploitable at runtime (injection, authentication bypasses, etc.).

### Software Composition Analysis (SCA)

Automated analysis of the software's dependency graph to identify SOUP/third-party components with known vulnerabilities (cross-referenced against NVD and similar databases). SCA results inform and are reconciled with the SBOM vulnerability assessment.

### Fuzz Testing

Supplying malformed, unexpected, or random inputs to the device's interfaces (network protocols, data parsing functions, user inputs) to identify robustness failures and potential security vulnerabilities.

### Vulnerability Chaining and Abuse/Misuse Testing

Testing aligned with ANSI/ISA 62443-4-1 §9.4 principles: evaluating how individual low-severity vulnerabilities can be combined (chained) to create higher-impact attacks; testing for abuse and misuse of the device's intended functionality.

### Independent Penetration Testing

An independent penetration test (distinct from developer-conducted testing) must be performed. The submission must document:
- Scope and boundaries of the penetration test
- Duration and depth of testing
- Methodologies and tools used
- Summary of findings (including severity ratings)
- Remediation status of identified vulnerabilities

### SBOM-Based Vulnerability Analysis

Systematic review of all SBOM components against NVD and CISA KEV for known vulnerabilities, with safety and security impact assessment for each identified vulnerability and documentation of compensating controls for unresolved findings.

---

## 9. Security Controls

The device must implement security controls proportionate to its risk profile and connectivity. FDA's premarket guidance identifies the following control domains:

| Domain | Examples |
|--------|---------|
| **Authentication and authorization** | Multi-factor authentication where warranted; role-based access control; session management; privileged access controls |
| **Cryptography** | Encryption of data at rest and in transit using current approved algorithms; key management and rotation; certificate management |
| **Code, data, and execution integrity** | Cryptographic code signing; tamper detection; integrity verification of updates before installation |
| **Confidentiality** | Data minimization; access controls on sensitive data; de-identification where applicable |
| **Event detection, logging, and audit** | Security event logging; audit trails for privileged actions; log protection against tampering |
| **Resiliency and recovery** | Fail-safe states; backup and restore capabilities; recovery from attack without loss of critical safety functions |
| **Firmware and software updatability** | Secure, authenticated update mechanism; rollback capability where appropriate; update delivery infrastructure security |

Security controls must be documented in the security architecture and verified through security testing. Residual risks from limitations of security controls must be addressed in the security risk management report.

---

## 10. Post-Market Cybersecurity Plan and CVD (§524B(b)(1))

### Statutory Requirement

FD&C Act §524B(b)(1) requires the submission to include **a plan to monitor, identify, and address post-market cybersecurity vulnerabilities**, including a **Coordinated Vulnerability Disclosure (CVD) process**.

### Cybersecurity Management Plan Content

The plan must address:

- **Responsible personnel:** Individuals or roles responsible for vulnerability monitoring, assessment, and response
- **Vulnerability monitoring sources:** Sources actively monitored, including:
  - NIST National Vulnerability Database (NVD)
  - CISA Known Exploited Vulnerabilities (KEV) catalog
  - Third-party component supplier security advisories
  - Independent security researcher reports
- **Monitoring frequency:** How often each source is reviewed; real-time alerting for critical vulnerabilities where available
- **Periodic security testing:** Schedule for ongoing security assessments (penetration testing, vulnerability scanning) post-clearance
- **Patch development and release timeline:** Defined timelines for moving from vulnerability identification to patch release; justification for the timeline
- **Update delivery processes:** Mechanisms for delivering security updates to deployed devices; authentication of updates; user notification
- **Patching capability:** The proportion of deployed devices that can receive and apply security updates; documentation of any constraints on updateability
- **Customer communications:** Process for notifying customers, healthcare delivery organizations (HDOs), and users of identified vulnerabilities and available remediation

### Coordinated Vulnerability Disclosure (CVD)

The CVD process defines how the manufacturer will receive, coordinate, and publicly disclose information about cybersecurity vulnerabilities discovered by external researchers. The CVD must include:

- A publicly accessible mechanism for researchers and users to report vulnerabilities (e.g., a security email address, web form, or bug bounty program)
- Internal triage and response process for received reports
- Timelines for acknowledgment, investigation, and remediation
- Conditions and process for public disclosure of vulnerability information
- Coordination with CISA and other relevant authorities for critical vulnerabilities

---

## 11. Patch Cadence (§524B(b)(2))

FD&C Act §524B(b)(2) establishes two distinct patch cadence requirements:

| Requirement | Trigger | Cadence |
|-------------|---------|---------|
| §524B(b)(2)(A) — Regular cycle patching | Known unacceptable vulnerabilities that do not create an immediately uncontrolled risk | Updates and patches made available on a **regular, reasonably-justified cycle**; the cycle must be documented and justified |
| §524B(b)(2)(B) — Out-of-cycle critical patching | Critical vulnerabilities creating **uncontrolled risk** | Updates and patches made available **as soon as possible** out of the regular cycle |

The submission must describe both patch cadences, document the justification for the regular cycle timeline, and explain the criteria used to classify a vulnerability as requiring out-of-cycle response.

### End-of-Support Planning

The submission must address end-of-support (EOS) and end-of-life (EOL) planning:
- Documented EOS/EOL dates for the device and for each third-party component in the SBOM
- Pre-established process for transitioning customers when EOS/EOL is reached
- Design-for-patchability considerations: sufficient storage and processing headroom for security updates; modular design to allow replacement of EOL third-party components; source-code escrow where applicable

---

## 12. Required artifacts

> The audit uses this checklist to verify that all cybersecurity submission requirements are addressed for cyber devices. Items carry the primary citation.

- [ ] **Cyber-device determination** — documented three-prong analysis (§524B(c)): (1) software included, (2) internet connectivity capability, (3) characteristics that could be vulnerable; conclusion with rationale for each prong. _Cite: FD&C Act §524B(c) (21 USC 360n-2(c)); FDA premarket cybersecurity guidance (verify current version at fda.gov)._
- [ ] **Secure Product Development Framework (SPDF) description** — narrative or documentation showing that the device was designed and developed within an SPDF spanning the TPLC, aligned with 21 CFR 820.30 / QMSR design controls. _Cite: FDA premarket cybersecurity guidance; FD&C Act §524B(b)(2)._
- [ ] **Threat model** — documented threat analysis covering the whole system end-to-end (device, interfaces, external systems, supply chain, deployment, maintenance, decommissioning); assets, trust boundaries, threat scenarios, and attack surface identified; methodology stated. _Cite: FDA premarket cybersecurity guidance (verify current version)._
- [ ] **Security risk assessment** — security risks assessed using exploitability-based methodology (not ISO 14971 harm-probability alone); CISA KEV catalog addressed; security risk management report documenting residual risks and controls. _Cite: FDA premarket cybersecurity guidance; ANSI/AAMI SW96:2023 (verify current recognition number live); AAMI TIR57:2016(R2023)._
- [ ] **SBOM — NTIA seven fields present for all components** — machine-readable SBOM (SPDX, CycloneDX, or SWID) with all seven NTIA minimum data fields: Supplier Name, Component Name, Version, Other Unique Identifiers, Dependency Relationship, Author of SBOM Data, Timestamp; all transitive dependencies included; Known Unknowns documented. _Cite: FD&C Act §524B(b)(3); NTIA "Minimum Elements for a Software Bill of Materials," July 2021._
- [ ] **SBOM — FDA additions: software level of support and EOL dates** — per-component level of support designation and end-of-support/EOL date for all components (in-house and third-party/open-source). _Cite: FDA premarket cybersecurity guidance (verify current version)._
- [ ] **SBOM — machine-readable format** — SBOM provided in SPDX (ISO/IEC 5962), CycloneDX (OWASP), or SWID tags (ISO/IEC 19770-2). _Cite: FDA premarket cybersecurity guidance; FD&C Act §524B(b)(3)._
- [ ] **SBOM-based vulnerability analysis** — all SBOM components cross-referenced against NVD and CISA KEV; safety and security risk assessment for each identified vulnerability; compensating controls documented for unresolved vulnerabilities. _Cite: FDA premarket cybersecurity guidance; FD&C Act §524B(b)(3)._
- [ ] **Security architecture — Global System View** — full system architecture showing hardware, software, communication links, external systems, and trust boundaries. _Cite: FDA premarket cybersecurity guidance._
- [ ] **Security architecture — Multi-Patient Harm View** — depicts scenarios in which a single attack could simultaneously affect multiple patients. _Cite: FDA premarket cybersecurity guidance._
- [ ] **Security architecture — Updateability and Patchability View** — shows update delivery, authentication, application, and verification mechanisms and their security controls. _Cite: FDA premarket cybersecurity guidance._
- [ ] **Security architecture — Security Use Case Views** — use-case diagrams illustrating security control application in key operational scenarios. _Cite: FDA premarket cybersecurity guidance._
- [ ] **Security testing — SAST and DAST results** — outcomes of static and dynamic application security testing; identified findings and their disposition. _Cite: FDA premarket cybersecurity guidance._
- [ ] **Security testing — Software Composition Analysis (SCA)** — automated dependency analysis identifying known vulnerable components; reconciled with SBOM. _Cite: FDA premarket cybersecurity guidance._
- [ ] **Security testing — Fuzz testing results** — fuzz testing of device interfaces for robustness and security vulnerabilities; findings and disposition documented. _Cite: FDA premarket cybersecurity guidance; ANSI/ISA 62443-4-1 §9.4._
- [ ] **Security testing — Independent penetration testing** — penetration test performed by a tester independent of the development team; scope, duration, methodology, findings, severity ratings, and remediation status documented. _Cite: FDA premarket cybersecurity guidance._
- [ ] **§524B(b)(1) Cybersecurity Management Plan** — plan for post-market vulnerability monitoring (NVD, CISA KEV, supplier advisories, researchers), periodic security testing, patch development and release timelines, update delivery processes, patching capability, and customer communications. _Cite: FD&C Act §524B(b)(1) (21 USC 360n-2(b)(1)); FDA premarket cybersecurity guidance._
- [ ] **Coordinated Vulnerability Disclosure (CVD) process** — publicly accessible vulnerability reporting mechanism; triage, investigation, and remediation process; disclosure timelines and conditions; coordination process for critical vulnerabilities. _Cite: FD&C Act §524B(b)(1); FDA premarket cybersecurity guidance._
- [ ] **Patch cadence — regular cycle (§524B(b)(2)(A))** — defined regular patching cycle for known unacceptable vulnerabilities; cycle timeline documented with justification. _Cite: FD&C Act §524B(b)(2)(A) (21 USC 360n-2(b)(2)(A))._
- [ ] **Patch cadence — out-of-cycle critical patching (§524B(b)(2)(B))** — defined process for out-of-cycle emergency patching for critical vulnerabilities creating uncontrolled risk; criteria for triggering out-of-cycle response documented. _Cite: FD&C Act §524B(b)(2)(B) (21 USC 360n-2(b)(2)(B))._

---

*End of `05-cybersecurity.md`*
