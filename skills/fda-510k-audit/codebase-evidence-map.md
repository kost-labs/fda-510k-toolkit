# Codebase Evidence Map

Use this file alongside `evidence-index.json` (produced by `scripts/scan-repo.py`) to locate
engineering evidence for each regulatory domain during the audit.

---

## How to read `evidence-index.json`

`scan-repo.py` walks the target repo and emits a JSON file with these top-level keys:

| Key | What it captures |
|-----|-----------------|
| `languages` | Detected programming languages (from dependency manifests and project files) |
| `build_systems` | Detected build tools (npm, make, docker, dotnet, …) |
| `test_dirs` | Paths to directories named `test`, `tests`, or `*.tests` |
| `ci_files` | Paths to CI workflow files (GitHub Actions, Azure Pipelines, GitLab CI, Jenkinsfile) |
| `dependency_manifests` | Paths to package manifests (requirements.txt, package.json, go.mod, …) |
| `sbom_present` | Boolean — true if an SBOM file (SPDX or CycloneDX format) was found |
| `evidence_dirs` | Boolean map for top-level dirs named `risk`, `quality`, `docs`, `regulatory` |
| `vcs` | `{"git": true/false}` — whether a `.git` directory was found |
| `errors` | Non-fatal walk errors; review before relying on the index |

**Usage pattern:** Read `evidence-index.json` first to understand what the repo already exposes,
then open the referenced paths and directories directly in the repo to read artifact content.

---

## Domain-to-evidence mapping

### Domain 01 — Regulatory Strategy
*No direct engineering artifact; evidence comes from documents.*
Look in: `evidence_dirs.regulatory` → `regulatory/` folder for strategy memos, predicate
comparisons, and submission correspondence.

---

### Domain 02 — Software Documentation (IEC 62304)
Primary evidence in the repo:
- `test_dirs` → presence of automated test suites confirms unit and integration test coverage.
- `ci_files` → CI pipelines that run tests and static analysis demonstrate documented V&V execution.
- Source code structure itself → module boundaries, README files, and API docs contribute to the
  Software Development Plan (SDP) and Software Design Specification (SDS) record.

Look in: `docs/`, `regulatory/`, inline code comments, and any generated HTML/PDF documentation.

---

### Domain 03 — Risk Management (ISO 14971)
Primary evidence in the repo:
- `evidence_dirs.risk` → a top-level `risk/` folder is the strongest signal; expect hazard logs,
  FMEA tables, or risk control measures here.
- `evidence_dirs.docs` + `evidence_dirs.regulatory` → risk summary reports may live here.
- Issue tracker links and ADRs (Architecture Decision Records) can serve as supplementary evidence.

---

### Domain 04 — Software Lifecycle (Configuration Management, SDP)
Primary evidence in the repo:
- `vcs.git` → a Git repo with commit history provides the baseline CM record.
- Branch naming conventions and release tags (check `git tag -l`) confirm version control discipline.
- `ci_files` → pipeline definitions that enforce branch protection and automated checks support the
  CM plan.
- Changelog or RELEASES file → traceability from versions to requirements.

---

### Domain 05 — Cybersecurity (§524B, SBOM, Patch Management)
Primary evidence in the repo:
- `sbom_present` → an SBOM file (CycloneDX `.cdx.json`, SPDX `.spdx`, or `bom.xml`) is required
  for §524B-covered devices.
- `dependency_manifests` → package manifests allow manual SBOM construction if no formal SBOM
  exists; note every manifest path as a gap if `sbom_present` is false.
- `ci_files` → look for dependency-scanning steps (Dependabot, Snyk, OWASP Dependency-Check, Trivy).
- Configuration and secret handling → search for hardcoded credentials, `.env` files committed to
  version control, and secrets management tooling (Vault, AWS Secrets Manager references).

---

### Domain 06 — Quality Management System (QMSR / 21 CFR 820)
Primary evidence in the repo:
- `vcs.git` → change control record.
- `evidence_dirs.quality` → a top-level `quality/` folder may contain SOPs, NCRs, CAPA records,
  or audit trails.
- `evidence_dirs.regulatory` → submission-ready QMS documentation.
- Release tags and CI gate approvals provide an electronic change-control trail.

---

### Domain 07 — Usability / Human Factors (HFE/UE)
*Evidence is primarily in documents, not source code.*
Look in: `evidence_dirs.docs` or `evidence_dirs.regulatory` for formative/summative study reports,
task analysis tables, and use-error risk controls. UI source code (component files) may reference
accessibility standards or usability test IDs in comments.

---

### Domain 08 — AI/ML (if applicable)
Primary evidence in the repo:
- Model files, training scripts, and dataset references in source tree.
- `ci_files` → automated model validation pipelines.
- `evidence_dirs.docs` → AI/ML model card, intended use statement, bias analysis.
- Dependency manifests → ML frameworks (TensorFlow, PyTorch, scikit-learn) confirm AI/ML scope.

If `languages` does not include Python or R and no ML framework appears in manifests, this domain
may be N-A — confirm with the device profile.

---

### Domain 09 — Clinical Performance / Analytical Validation
*Evidence is primarily in study documents, not source code.*
Look in: `evidence_dirs.docs` or `evidence_dirs.regulatory` for clinical evaluation reports, bench
test data, or analytical performance studies. Test scripts in `test_dirs` may exercise clinical
algorithms — review for pass/fail thresholds.

---

### Domain 10 — Labeling
*No source-code artifact; evidence is in document files.*
Look in: `evidence_dirs.docs`, `evidence_dirs.regulatory`, or a `labeling/` subdirectory for IFU
drafts, device label artwork, and UDI documentation.

---

## Quick interpretation guide

| `evidence-index.json` signal | Likely domains affected | Common gap if absent |
|------------------------------|------------------------|----------------------|
| `test_dirs` non-empty | 02, 04 | No automated test evidence |
| `ci_files` non-empty | 02, 04, 05, 06 | No automated V&V gate |
| `sbom_present: true` | 05 | §524B SBOM gap |
| `dependency_manifests` present | 05 | SBOM must cover all listed packages |
| `vcs.git: true` | 04, 06 | Configuration management baseline |
| `evidence_dirs.risk: true` | 03 | Risk file folder exists; verify content |
| `evidence_dirs.quality: true` | 06 | QMS folder exists; verify content |
| `evidence_dirs.docs: true` | 07, 09, 10 | Documentation folder; verify completeness |
| `evidence_dirs.regulatory: true` | 01, 06, 10 | Regulatory folder; verify submission docs |

---

*This map reflects typical repository conventions. Actual evidence locations vary by project.
Always verify by opening the files referenced in `evidence-index.json`.*
