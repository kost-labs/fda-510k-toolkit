# Design: FDA 510(k) Software-Device Audit Skill

**Date:** 2026-06-29
**Status:** Approved design — ready for implementation planning

## Summary

A self-contained, **generic** Claude Code skill (`fda-510k-audit`) that audits a medical-device
software codebase for FDA 510(k) submission readiness. It maps both the **regulatory documentation**
and the **engineering evidence** in a target project against curated, citation-backed FDA reference
files, then produces a layered deliverable: a traceability checklist (data), a narrative gap report
(humans), and a prioritized remediation backlog (action).

The skill is built to live in a **public GitHub repository** and must stay fully generic. No specific
device, company, or product is referenced anywhere in the skill, its reference files, templates,
scripts, or design/planning docs. Device-specific facts are produced at runtime by a `device-profile`
action that writes a profile **into the audited project**, never into this repo.

## Goals

- Act as an "internal mock auditor" that identifies gaps in process, tooling, and documentation
  against FDA 510(k) software requirements.
- Be comprehensive: cover both submission documentation and engineering/process evidence.
- Be reproducible and auditable: knowledge lives in version-pinned reference files that cite the
  specific FDA guidance / consensus standard for each requirement.
- Be reusable for any software-based device via a runtime device profile.
- Cover AI/ML expectations proportionately — risk-scaled, not assuming high-risk diagnostic AI.

## Non-goals

- Not regulatory or legal advice; not a substitute for a regulatory affairs professional or an
  actual FDA review.
- Does not author the substantive submission content (e.g., the substantial-equivalence argument);
  it checks for the presence and adequacy of such artifacts.
- Does not hardcode FDA standard recognition numbers or assert guidance currency — these are flagged
  for live verification.

## Scope boundary / disclaimer

Every generated report opens with a fixed disclaimer stating the tool is an internal gap-analysis aid
only, not regulatory/legal advice, not an FDA pre-review, and that guidance versions and consensus-
standard recognition numbers must be independently verified against current FDA sources (FDA guidance
is revised over time; recognition numbers must be looked up live in the FDA Recognized Consensus
Standards database).

## Architecture

A single skill using progressive disclosure: a lean `SKILL.md` router plus on-demand reference files,
templates, and one helper script.

```
fda-501k-toolkit/                          # public, generic repo
├── .claude/skills/fda-510k-audit/
│   ├── SKILL.md                           # router: when-to-use, numbered workflow, pointers
│   ├── references/                        # generic, citation-pinned domain files (one level deep)
│   │   ├── 00-device-profile-guide.md
│   │   ├── 01-regulatory-strategy.md
│   │   ├── 02-software-documentation.md
│   │   ├── 03-risk-management.md
│   │   ├── 04-software-lifecycle.md
│   │   ├── 05-cybersecurity.md
│   │   ├── 06-quality-system.md
│   │   ├── 07-usability-human-factors.md
│   │   ├── 08-ai-ml.md
│   │   ├── 09-clinical-performance.md
│   │   └── 10-labeling.md
│   ├── codebase-evidence-map.md
│   ├── templates/
│   │   ├── device-profile.md
│   │   ├── traceability-checklist.md
│   │   ├── gap-report.md
│   │   └── remediation-backlog.md
│   └── scripts/
│       └── scan-repo.py
├── README.md
└── LICENSE
```

### Authoring conventions (from Claude skill best practices)

- `SKILL.md` body under ~500 lines; acts as a table of contents/router, not an encyclopedia.
- `description` frontmatter: third person, starts "Use when…", includes trigger keywords, and does
  NOT summarize the workflow steps (so the agent reads the body rather than shortcutting on the
  description).
- Reference files are exactly one level deep from `SKILL.md`; each file >100 lines opens with a table
  of contents. SKILL.md signposts each with explicit "read X.md when Y" pointers.
- Forward slashes in all paths; no `@path` auto-loading links.
- The script states explicit execute-intent ("run scan-repo.py to produce evidence-index.json"),
  handles missing files/permissions gracefully, and prints what it could not read (no silent gaps).

## Components

### 1. Device profile (runtime action)

Workflow step #1, run once per target project. The skill interviews the codebase and user and writes
`device-profile.md` into the audited project (default `<target>/regulatory/device-profile.md`). It
captures the three decisions every other domain scales from:

1. Intended use / indications for use.
2. Device classification + product code + 510(k) type (Traditional / Special / Abbreviated).
3. Documentation Level (Basic vs Enhanced), IEC 62304 safety class (A/B/C), cyber-device status,
   and whether any AI/ML function is in regulatory scope.

`references/00-device-profile-guide.md` explains, generically, how to make each determination (citing
the relevant FDA framework and, as neutral examples, the kinds of product classes that apply to
imaging/software devices). The repo ships only the blank template; the filled profile lives in the
target project. All later steps read this profile; if it is absent, the audit halts at step 1.

### 2. Reference files (the knowledge base)

One generic, version-pinned file per regulatory domain. Each requirement is written as a checklist-
style item with its FDA citation. Domains:

- **01 Regulatory strategy** — 510(k) types; substantial equivalence; predicate selection; intended
  use vs indications; RTA acceptance checklist; eSTAR.
- **02 Software documentation** — June 2023 "Content of Premarket Submissions for Device Software
  Functions": Documentation Level (Basic vs Enhanced) triggers, and the 10 documentation elements
  (Documentation Level Evaluation, Software Description, Risk Management File, SRS, Architecture
  Design Chart, SDS, Development/Config/Maintenance practices, V&V testing, Version History,
  Unresolved Anomalies), including which differ by level.
- **03 Risk management** — ISO 14971:2019 process (plan → analysis → evaluation → control priority
  order → residual/overall residual → report → production/post-production); software FMEA caveats;
  security risk via AAMI TIR57 / ANSI-AAMI SW96.
- **04 Software lifecycle** — IEC 62304 safety classes A/B/C; per-class processes/artifacts
  (clauses 5–9); SOUP management.
- **05 Cybersecurity** — FD&C Act §524B (cyber-device definition; CVD plan; secure processes/patches;
  SBOM); SPDF; threat modeling; security architecture views; security testing; security controls;
  SBOM minimum elements; postmarket planning required at premarket.
- **06 Quality system** — QMSR / 21 CFR 820.30 design controls; DHF/DMR/DHR; requirements
  traceability matrix.
- **07 Usability / human factors** — IEC 62366-1 process and Usability Engineering File; use-related
  risk analysis; critical tasks; FDA HF Content guidance categories; risk-proportionate depth.
- **08 AI/ML** — GMLP guiding principles; PCCP (voluntary, risk-scaled); data management, performance
  validation, train/test independence; proportionate treatment for low-risk/supporting ML functions.
- **09 Clinical / performance** — performance testing evidence; reference standard / ground truth;
  test dataset representativeness; relevant CADe/performance guidance where applicable.
- **10 Labeling** — 21 CFR 801/830; UDI incl. stand-alone software UDI; cybersecurity labeling;
  electronic-IFU constraints.

Each file pins the guidance/standard version and date it was written against and points to the live
FDA landing page, with an explicit note that currency and recognition numbers must be re-verified.

### 3. Codebase evidence map

`codebase-evidence-map.md` — generic guidance on where engineering evidence typically lives in a
software-device repo (tests, CI/CD configs, dependency manifests/SBOM, version control, risk/quality/
docs/regulatory folders, config and secret handling) and how each maps to the domains above.

### 4. Helper script

`scripts/scan-repo.py` — deterministic, dependency-free. Input: target path. Output:
`evidence-index.json` describing detected languages/build systems, test directories and approximate
test counts, CI pipeline files, dependency manifests and whether an SBOM is present, presence of
risk/quality/docs/regulatory folders, version-control metadata, and config/secret-handling signals.
It collects evidence and does not judge; the domain audits interpret it. It handles missing files and
permission errors and reports what it could not read.

### 5. Output templates

- **device-profile.md** — profile scaffold written into the target project.
- **traceability-checklist.md** — data layer: per-domain table
  `Requirement | FDA citation | Evidence found (path/none) | Status (Met/Partial/Missing/N-A) |
  Severity (Critical/Major/Minor)`.
- **gap-report.md** — human layer: disclaimer header, executive summary, per-domain readiness scores,
  narrative findings, top risks.
- **remediation-backlog.md** — action layer:
  `ID | Domain | Gap | Recommended action | Severity | Est. effort | Dependencies`, severity-sorted.

## Audit workflow

A structured, resumable run. SKILL.md presents this as a copyable checklist:

1. **Build/refresh device profile** — run the device-profile action; write/update `device-profile.md`
   in the target project. Gate: if no profile exists, stop here.
2. **Map the codebase** — run `scan-repo.py` to produce `evidence-index.json`.
3. **Audit each domain (01–10)** — compare required artifacts (scaled by the profile) against the
   evidence index and repo contents; each finding becomes a checklist row. Domains are self-contained
   and may be audited in parallel via subagents.
4. **Score** — roll up per-domain readiness, weighted by severity, into the checklist summary.
5. **Write the narrative report** — populate `gap-report.md` from the checklist data.
6. **Derive the backlog** — convert each gap into a prioritized remediation task with effort estimate.
7. **Self-check** — verify against a completeness rubric (every domain covered, every Critical gap has
   a backlog item, disclaimer present) before declaring done.

## Data flow

```
target project ──▶ device-profile action ──▶ <target>/regulatory/device-profile.md
                                                      │
                              scan-repo.py ──▶ evidence-index.json
                                                      │
                 references/01..10 + profile + evidence ──▶ traceability-checklist.md
                                                      │
                              scoring ──▶ gap-report.md ──▶ remediation-backlog.md
```

## Error handling and currency

- Missing device profile halts the audit with a clear instruction to run step 1.
- The scan script never fails silently; unreadable paths are reported.
- Reference files pin a "written against" version/date and instruct live re-verification of guidance
  currency and FDA consensus-standard recognition numbers.
- AI/ML and human-factors depth is explicitly risk-scaled so low-risk/supporting functions are not
  over-audited.

## Testing / validation approach

Per skill-authoring best practice, validate the skill against representative scenarios:
a Basic-Documentation-Level device, an Enhanced-Documentation-Level device, a cyber device with an
SBOM, and a device with a low-risk supporting ML function — confirming the profile correctly scales
each domain's expectations and that the three output artifacts are produced and internally consistent.

## Open items for implementation

- Final wording of the `SKILL.md` `description` trigger.
- The completeness rubric used in step 7.
- The exact `evidence-index.json` schema.
- Per-domain severity weighting for the readiness score.
