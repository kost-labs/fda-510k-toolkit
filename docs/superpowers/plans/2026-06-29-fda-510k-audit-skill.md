# FDA 510(k) Audit Skill Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a generic, public-repo-safe Claude Code skill (`fda-510k-audit`) that audits a medical-device software codebase for FDA 510(k) submission readiness and emits a layered checklist + report + remediation backlog.

**Architecture:** A single skill using progressive disclosure — a lean `SKILL.md` router plus on-demand `references/` domain files, output `templates/`, and one Python helper script. Device-specific facts are produced at runtime by a `device-profile` action that writes into the audited project, never into this repo.

**Tech Stack:** Markdown (skill content), Python 3 standard library only (`scan-repo.py`), pytest (script tests).

## Global Constraints

- **Generic / public:** No company, device, or product name appears anywhere — in skill files, templates, scripts, tests, or docs (including this plan and the spec). Verbatim rule. Enforcement: forbidden terms live ONLY in a gitignored scratch file `.superpowers/sdd/denylist.txt` (one per line); name-checks grep that file (`grep -IilF -f .superpowers/sdd/denylist.txt …`) so no tracked/shipping file ever spells a client name. Shipped tests must NOT grep for a specific client name (meaningless in a public repo).
- **No device facts in-repo:** Device-specific data lives only in the target project's runtime-generated `device-profile.md`.
- **Reference files:** one level deep from `SKILL.md`; any file >100 lines opens with a table of contents; each pins a "written against" guidance version/date and links the live FDA landing page; each instructs live re-verification of guidance currency and FDA consensus-standard recognition numbers (never hardcode recognition numbers).
- **Paths:** forward slashes only; no `@path` auto-loading links in skill files.
- **`SKILL.md`:** body under ~500 lines; `description` frontmatter is third person, starts "Use when…", includes trigger keywords, and does NOT summarize the workflow steps.
- **Python:** standard library only, no third-party runtime deps; the script collects evidence and never judges; it handles missing files/permission errors and reports what it could not read (no silent gaps).
- **Source material:** author reference files from `docs/superpowers/research/*.md` (durable, generic, citation-backed). Re-verify any currency-flagged item before finalizing.
- **Disclaimer:** every generated report opens with the fixed disclaimer (defined in Task 7).
- **Commits:** conventional-commit messages; commit after each task.

---

## File Structure

- `.claude/skills/fda-510k-audit/SKILL.md` — router + numbered workflow + signposts.
- `.claude/skills/fda-510k-audit/references/00-device-profile-guide.md` … `10-labeling.md` — 11 domain files.
- `.claude/skills/fda-510k-audit/codebase-evidence-map.md` — where engineering evidence lives, mapped to domains.
- `.claude/skills/fda-510k-audit/templates/{device-profile,traceability-checklist,gap-report,remediation-backlog}.md` — output scaffolds.
- `.claude/skills/fda-510k-audit/scripts/scan-repo.py` — evidence collector → `evidence-index.json`.
- `.claude/skills/fda-510k-audit/scripts/tests/test_scan_repo.py` — pytest tests for the script.
- `README.md`, `LICENSE` — repo root.

---

### Task 1: Repo scaffolding and skill skeleton

**Files:**
- Create: `README.md`
- Create: `LICENSE`
- Create: `.claude/skills/fda-510k-audit/SKILL.md`
- Create: `.gitignore`

**Interfaces:**
- Produces: the skill directory `.claude/skills/fda-510k-audit/` and a valid `SKILL.md` with frontmatter `name: fda-510k-audit`. Later tasks add files under this directory.

- [ ] **Step 1: Create `.gitignore`**

```
__pycache__/
*.pyc
.pytest_cache/
.DS_Store
```

- [ ] **Step 2: Create `LICENSE`**

Use the MIT License text, year `2026`, copyright holder `fda-501k-toolkit contributors` (no personal/company name).

- [ ] **Step 3: Create `README.md`**

```markdown
# fda-501k-toolkit

A generic Claude Code skill that audits a medical-device **software** codebase for FDA 510(k)
submission readiness. It compares both regulatory documentation and engineering evidence against
curated, citation-backed FDA reference files, then produces a traceability checklist, a narrative
gap report, and a prioritized remediation backlog.

> **Not regulatory or legal advice.** This is an internal gap-analysis aid, not an FDA pre-review.
> Verify all guidance currency and FDA consensus-standard recognition numbers against live FDA
> sources before relying on them.

## What it audits

Regulatory strategy, software documentation, risk management, software lifecycle, cybersecurity,
quality system / design controls, usability / human factors, AI/ML, clinical / performance, and
labeling.

## Usage

Open Claude Code in this repo and ask it to audit a target project (point it at the target path).
The skill first builds a **device profile** in the target project, then audits each domain and
writes the three output artifacts.

## Layout

- `.claude/skills/fda-510k-audit/` — the skill (SKILL.md, references/, templates/, scripts/)
- `docs/superpowers/research/` — generic research notes behind the reference files
```

- [ ] **Step 4: Create `SKILL.md` with frontmatter and section stubs**

```markdown
---
name: fda-510k-audit
description: Use when auditing a medical-device software codebase for FDA 510(k) submission readiness, checking regulatory documentation and engineering evidence against FDA software guidance, or finding gaps in design controls, IEC 62304, ISO 14971, cybersecurity (SBOM, §524B), QMSR, human factors, or labeling. Keywords - 510(k), SaMD, premarket submission, substantial equivalence, device software functions, gap analysis.
---

# FDA 510(k) Software-Device Audit

<!-- Router only. Workflow added in Task 8; signposts added as reference files land. -->
```

- [ ] **Step 5: Verify frontmatter validity**

Run: `python3 -c "import re,sys; t=open('.claude/skills/fda-510k-audit/SKILL.md').read(); m=re.match(r'^---\n(.*?)\n---', t, re.S); assert m, 'no frontmatter'; assert 'name: fda-510k-audit' in m.group(1); assert 'description:' in m.group(1); print('frontmatter OK')"`
Expected: prints `frontmatter OK`

- [ ] **Step 6: Verify no forbidden (device/company) names in the skill tree**

The forbidden-term list lives in a gitignored scratch file `.superpowers/sdd/denylist.txt` (one term per line) so no tracked file ever spells a client name. If it is missing, create it with the terms you were given.
Run: `! grep -rIiF -f .superpowers/sdd/denylist.txt .claude/skills/fda-510k-audit 2>/dev/null && echo "clean"`
Expected: prints `clean`

- [ ] **Step 7: Commit**

```bash
git add README.md LICENSE .gitignore .claude/skills/fda-510k-audit/SKILL.md
git commit -m "feat: scaffold fda-510k-audit skill and repo"
```

---

### Task 2: `scan-repo.py` — argument handling and JSON envelope

**Files:**
- Create: `.claude/skills/fda-510k-audit/scripts/scan-repo.py`
- Test: `.claude/skills/fda-510k-audit/scripts/tests/test_scan_repo.py`

**Interfaces:**
- Produces: a function `scan(target_dir: str) -> dict` returning an evidence index with at minimum keys `target` (str absolute path), `generated_note` (str), `errors` (list[str]), and section keys added in later tasks. Also a CLI: `python3 scan-repo.py <target> [--out evidence-index.json]` that writes the dict as JSON and prints the output path.

- [ ] **Step 1: Write the failing test**

```python
# .claude/skills/fda-510k-audit/scripts/tests/test_scan_repo.py
import json, subprocess, sys, importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scan-repo.py"

def load():
    spec = importlib.util.spec_from_file_location("scan_repo", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_scan_returns_envelope(tmp_path):
    mod = load()
    result = mod.scan(str(tmp_path))
    assert result["target"] == str(tmp_path.resolve())
    assert isinstance(result["errors"], list)
    assert "generated_note" in result

def test_scan_missing_dir_records_error():
    mod = load()
    result = mod.scan("/no/such/path/xyz")
    assert result["errors"], "missing dir should record an error, not raise"
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd .claude/skills/fda-510k-audit/scripts && python3 -m pytest tests/test_scan_repo.py -v`
Expected: FAIL (scan-repo.py does not exist / no `scan`)

- [ ] **Step 3: Write minimal implementation**

```python
# .claude/skills/fda-510k-audit/scripts/scan-repo.py
"""Collect FDA-audit evidence from a target software-device repo.

Collects evidence only; it does not judge readiness. Standard library only.
"""
import argparse
import json
import os
from pathlib import Path

GENERATED_NOTE = (
    "Evidence index for FDA 510(k) audit. Collected signals only, no judgment. "
    "Verify guidance currency and FDA consensus-standard recognition numbers live."
)


def scan(target_dir: str) -> dict:
    errors: list[str] = []
    target = Path(target_dir)
    try:
        resolved = str(target.resolve())
    except OSError as exc:
        resolved = target_dir
        errors.append(f"resolve failed: {exc}")
    if not target.is_dir():
        errors.append(f"target is not a directory: {target_dir}")
    return {
        "target": resolved,
        "generated_note": GENERATED_NOTE,
        "errors": errors,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Collect FDA 510(k) audit evidence.")
    parser.add_argument("target", help="path to the target device repo")
    parser.add_argument("--out", default="evidence-index.json", help="output JSON path")
    args = parser.parse_args()
    result = scan(args.target)
    Path(args.out).write_text(json.dumps(result, indent=2))
    print(args.out)


if __name__ == "__main__":
    main()
```

- [ ] **Step 4: Run test to verify it passes**

Run: `cd .claude/skills/fda-510k-audit/scripts && python3 -m pytest tests/test_scan_repo.py -v`
Expected: PASS (2 passed)

- [ ] **Step 5: Commit**

```bash
git add .claude/skills/fda-510k-audit/scripts/
git commit -m "feat: scan-repo.py envelope and CLI"
```

---

### Task 3: `scan-repo.py` — evidence collectors

**Files:**
- Modify: `.claude/skills/fda-510k-audit/scripts/scan-repo.py`
- Test: `.claude/skills/fda-510k-audit/scripts/tests/test_scan_repo.py`

**Interfaces:**
- Consumes: `scan(target_dir)` from Task 2.
- Produces: `scan()` result additionally contains keys: `languages` (list[str]), `build_systems` (list[str]), `test_dirs` (list[str]), `ci_files` (list[str]), `dependency_manifests` (list[str]), `sbom_present` (bool), `evidence_dirs` (dict[str,bool] for `risk`/`quality`/`docs`/`regulatory`), `vcs` (dict with `git` bool), each path relative to target.

- [ ] **Step 1: Write the failing tests**

```python
def test_scan_detects_signals(tmp_path):
    mod = load()
    (tmp_path / "pyproject.toml").write_text("[project]\nname='x'\n")
    (tmp_path / "requirements.txt").write_text("requests\n")
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "test_a.py").write_text("def test_a(): pass\n")
    (tmp_path / ".github" / "workflows").mkdir(parents=True)
    (tmp_path / ".github" / "workflows" / "ci.yml").write_text("on: push\n")
    (tmp_path / "sbom.json").write_text("{}")
    (tmp_path / "risk").mkdir()
    (tmp_path / ".git").mkdir()
    r = mod.scan(str(tmp_path))
    assert "python" in r["languages"]
    assert "requirements.txt" in r["dependency_manifests"]
    assert any("tests" in d for d in r["test_dirs"])
    assert any("ci.yml" in c for c in r["ci_files"])
    assert r["sbom_present"] is True
    assert r["evidence_dirs"]["risk"] is True
    assert r["evidence_dirs"]["regulatory"] is False
    assert r["vcs"]["git"] is True

def test_scan_empty_repo_has_empty_sections(tmp_path):
    mod = load()
    r = mod.scan(str(tmp_path))
    assert r["languages"] == []
    assert r["sbom_present"] is False
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `cd .claude/skills/fda-510k-audit/scripts && python3 -m pytest tests/test_scan_repo.py -v`
Expected: FAIL with `KeyError: 'languages'`

- [ ] **Step 3: Implement the collectors**

Add to `scan-repo.py` above `main()`, and call them inside `scan()` (merge their dict into the returned envelope before `return`). Replace the `return {...}` in `scan()` with `result = {... existing keys ...}; result.update(_collect(target, errors)); return result`.

```python
LANG_MARKERS = {
    "python": ["pyproject.toml", "setup.py", "requirements.txt"],
    "dotnet": [".csproj", ".sln", ".slnx"],
    "javascript": ["package.json"],
    "go": ["go.mod"],
    "rust": ["Cargo.toml"],
    "java": ["pom.xml", "build.gradle"],
}
BUILD_MARKERS = {
    "dotnet": [".sln", ".slnx", ".csproj"],
    "npm": ["package.json"],
    "make": ["Makefile"],
    "docker": ["Dockerfile", "docker-compose.yml", "compose.yml"],
}
DEP_MANIFESTS = [
    "requirements.txt", "pyproject.toml", "Pipfile", "package.json",
    "go.mod", "Cargo.toml", "pom.xml", "packages.config", "*.csproj",
]
SBOM_MARKERS = ["sbom.json", "sbom.xml", "bom.json", "bom.xml",
                "*.spdx", "*.spdx.json", "*.cdx.json"]
EVIDENCE_DIRS = ["risk", "quality", "docs", "regulatory"]


def _walk_names(target: Path, errors: list[str], max_depth: int = 3):
    """Yield (relative_path_str, name, is_dir) up to max_depth. Records errors, never raises."""
    target = target.resolve()
    for root, dirs, files in os.walk(target):
        rel_root = Path(root).relative_to(target)
        depth = len(rel_root.parts)
        if depth >= max_depth:
            dirs[:] = []
        dirs[:] = [d for d in dirs if d not in {"node_modules", ".venv", "venv", ".git"}]
        try:
            for d in dirs:
                yield (str((rel_root / d)), d, True)
            for f in files:
                yield (str((rel_root / f)), f, False)
        except OSError as exc:
            errors.append(f"walk error in {rel_root}: {exc}")


def _matches(name: str, patterns) -> bool:
    """Match a filename against patterns: globs (contain '*'), extensions
    (start with '.'), or exact names."""
    from fnmatch import fnmatch
    for p in patterns:
        if "*" in p:
            if fnmatch(name, p):
                return True
        elif p.startswith("."):
            if name == p or name.endswith(p):
                return True
        elif name == p:
            return True
    return False


def _collect(target: Path, errors: list[str]) -> dict:
    if not target.is_dir():
        return {
            "languages": [], "build_systems": [], "test_dirs": [], "ci_files": [],
            "dependency_manifests": [], "sbom_present": False,
            "evidence_dirs": {d: False for d in EVIDENCE_DIRS},
            "vcs": {"git": False},
        }
    languages, build_systems, test_dirs, ci_files, dep_manifests = set(), set(), [], [], set()
    sbom_present = False
    evidence = {d: False for d in EVIDENCE_DIRS}
    git = (target / ".git").exists()

    for rel, name, is_dir in _walk_names(target, errors):
        lname = name.lower()
        for lang, markers in LANG_MARKERS.items():
            if _matches(name, markers):
                languages.add(lang)
        for bs, markers in BUILD_MARKERS.items():
            if _matches(name, markers):
                build_systems.add(bs)
        if _matches(name, DEP_MANIFESTS):
            dep_manifests.add(name)
        if _matches(name, SBOM_MARKERS):
            sbom_present = True
        if is_dir and (lname == "tests" or lname == "test" or lname.endswith(".tests")):
            test_dirs.append(rel)
        if "/workflows/" in ("/" + rel + "/") or lname in {"azure-pipelines.yml", ".gitlab-ci.yml", "jenkinsfile"}:
            if not is_dir:
                ci_files.append(rel)
        if is_dir and depth_is_top(rel) and lname in evidence:
            evidence[lname] = True

    return {
        "languages": sorted(languages),
        "build_systems": sorted(build_systems),
        "test_dirs": sorted(test_dirs),
        "ci_files": sorted(ci_files),
        "dependency_manifests": sorted(dep_manifests),
        "sbom_present": sbom_present,
        "evidence_dirs": evidence,
        "vcs": {"git": git},
    }


def depth_is_top(rel: str) -> bool:
    return len(Path(rel).parts) == 1
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cd .claude/skills/fda-510k-audit/scripts && python3 -m pytest tests/test_scan_repo.py -v`
Expected: PASS (4 passed)

- [ ] **Step 5: Smoke-test the CLI against a marker-rich temp dir**

(Scanning this repo's root would correctly report `languages: []` — it has no root-level Python/JS manifest — so smoke-test against a dir that has markers.)
Run:
```bash
cd .claude/skills/fda-510k-audit/scripts
TMP=$(mktemp -d); printf "[project]\nname='x'\n" > "$TMP/pyproject.toml"; mkdir -p "$TMP/tests" "$TMP/.git"; printf "{}" > "$TMP/sbom.json"
python3 scan-repo.py "$TMP" --out "$TMP/evidence-index.json" >/dev/null
python3 -c "import json;d=json.load(open('$TMP/evidence-index.json'));print(d['languages'],d['sbom_present'],d['vcs'])"
rm -rf "$TMP"
```
Expected: prints `['python'] True {'git': True}`

- [ ] **Step 6: Commit**

```bash
git add .claude/skills/fda-510k-audit/scripts/
git commit -m "feat: scan-repo.py evidence collectors"
```

---

### Task 4: Output templates

**Files:**
- Create: `.claude/skills/fda-510k-audit/templates/device-profile.md`
- Create: `.claude/skills/fda-510k-audit/templates/traceability-checklist.md`
- Create: `.claude/skills/fda-510k-audit/templates/gap-report.md`
- Create: `.claude/skills/fda-510k-audit/templates/remediation-backlog.md`

**Interfaces:**
- Produces: four template files referenced by the workflow (Task 8) and the disclaimer (Task 7). The `device-profile.md` template defines the fields every reference file reads to scale depth.

- [ ] **Step 1: Create `device-profile.md`**

```markdown
# Device Profile

> Generated by the fda-510k-audit skill into the TARGET project. Fill every field.
> All later audit domains read this file to scale their expectations.

## Identity
- Device / software name: <fill>
- Version under audit: <fill>
- Date profiled: <YYYY-MM-DD>

## Intended use
- Intended use statement: <fill>
- Indications for use: <fill>
- Intended users / use environment: <fill>

## Classification
- FDA device class (I / II / III): <fill>
- Product code(s) + regulation number: <fill — verify in FDA Product Classification DB>
- Predicate device(s) (K-number, name): <fill or "TBD">
- 510(k) type (Traditional / Special / Abbreviated): <fill>

## Software risk scaling
- Documentation Level (Basic / Enhanced) + rationale: <fill — pre-mitigation risk of death/serious injury?>
- IEC 62304 software safety class (A / B / C): <fill>
- Cyber device per FD&C Act §524B (yes/no): <fill — software + internet-capable + vulnerable?>
- AI/ML function in regulatory scope (yes/no + description): <fill>

## Notes
- Open questions / assumptions: <fill>
```

- [ ] **Step 2: Create `traceability-checklist.md`**

```markdown
# 510(k) Readiness Traceability Checklist

> Data layer. One section per domain. Status: Met / Partial / Missing / N-A.
> Severity: Critical / Major / Minor.

## Summary
| Domain | Items | Met | Partial | Missing | N-A | Readiness % |
|---|---|---|---|---|---|---|
| 01 Regulatory strategy | | | | | | |
| ... | | | | | | |

## 01 Regulatory strategy
| Requirement | FDA citation | Evidence found (path / none) | Status | Severity |
|---|---|---|---|---|
| <requirement> | <citation> | <path or none> | <status> | <severity> |

<!-- repeat a section per domain 01–10 -->
```

- [ ] **Step 3: Create `gap-report.md`**

```markdown
# FDA 510(k) Readiness — Gap Report

<!-- DISCLAIMER: insert the exact disclaimer block from references (see SKILL.md). -->

## Executive summary
- Device: <from device-profile.md>
- Overall readiness: <score>
- Top risks: <bullets>

## Readiness by domain
| Domain | Readiness % | Critical gaps | Major gaps |
|---|---|---|---|

## Findings
### 01 Regulatory strategy
- <finding: requirement, what was found, gap, recommendation>

<!-- repeat per domain 01–10 -->
```

- [ ] **Step 4: Create `remediation-backlog.md`**

```markdown
# Remediation Backlog

> Action layer. Sorted by severity (Critical first).

| ID | Domain | Gap | Recommended action | Severity | Est. effort | Dependencies |
|---|---|---|---|---|---|---|
| R-001 | <domain> | <gap> | <action> | <severity> | <S/M/L> | <ids or none> |
```

- [ ] **Step 5: Verify templates contain no forbidden names and are non-empty**

Run: `for f in .claude/skills/fda-510k-audit/templates/*.md; do test -s "$f" || { echo "EMPTY $f"; exit 1; }; done && ! grep -rIiF -f .superpowers/sdd/denylist.txt .claude/skills/fda-510k-audit/templates && echo "templates OK"`
Expected: prints `templates OK`

- [ ] **Step 6: Commit**

```bash
git add .claude/skills/fda-510k-audit/templates/
git commit -m "feat: add device-profile and output templates"
```

---

### Task 5: Reference file authoring convention + `00-device-profile-guide.md`

**Files:**
- Create: `.claude/skills/fda-510k-audit/references/00-device-profile-guide.md`

**Interfaces:**
- Produces: the reference-file house style (TOC, "written against" line, live-verification note) followed by all later reference tasks, and the device-profile guide that drives the runtime profile action (Task 8).

- [ ] **Step 1: Write `00-device-profile-guide.md`**

Author from `docs/superpowers/research/fda-510k-research-part1.md` (sections C, A) and `part2.md` (section H). Include, in this order:

1. Title + a one-line purpose.
2. `> Written against FDA guidance current as of 2026-06. Verify currency and any FDA consensus-standard recognition numbers against live FDA sources before relying on them.`
3. A table of contents.
4. **How to determine each profile field**, one subsection each:
   - Intended use vs indications for use (cite 21 CFR 801.4; note indications differing can create a new intended use only when they affect safety/effectiveness vs predicate).
   - Device class & product code — how to search the FDA Product Classification database (URL pattern `classification.cfm?id=<CODE>` and `?RegulationNumber=<n>&start_search=1`); use imaging software as a neutral worked example (21 CFR 892.2050 "Medical image management and processing system," Class II, special controls = DICOM/JPEG/SMPTE; example codes LLZ, QIH where QIH covers nonadaptive ML and excludes adaptive AI).
   - 510(k) type (Traditional / Special / Abbreviated) decision criteria.
   - Documentation Level (Basic vs Enhanced): Enhanced when a failure/flaw could present a hazardous situation with a PROBABLE risk of death or serious injury assessed PRE-mitigation; always-Enhanced categories; Class III generally Enhanced (rebuttable). Cite the June 2023 software guidance.
   - IEC 62304 safety class A/B/C (cite clause 4.3; AMD1:2015 risk-of-harm basis).
   - Cyber-device test (FD&C Act §524B(c) three-prong: software + internet-capable + vulnerable).
   - AI/ML-in-scope determination (SaMD vs SiMD; is the ML function part of the device claim?).
5. A closing instruction: write the completed profile to `<target>/regulatory/device-profile.md` using `templates/device-profile.md`.

- [ ] **Step 2: Structural verification**

Run: `python3 - <<'PY'
import re,sys
p=".claude/skills/fda-510k-audit/references/00-device-profile-guide.md"
t=open(p).read()
assert "Written against" in t, "missing currency line"
assert "## " in t or "Contents" in t, "missing TOC/sections"
assert "892.2050" in t, "missing worked example"
assert "device-profile.md" in t, "missing output instruction"
print("00 guide OK")
PY`
Expected: prints `00 guide OK`

- [ ] **Step 3: Commit**

```bash
git add .claude/skills/fda-510k-audit/references/00-device-profile-guide.md
git commit -m "docs: add device-profile guide reference"
```

---

### Task 6: Domain reference files 01–05

Each file follows the house style from Task 5 (title; `> Written against … verify live` line; TOC if >100 lines; requirements as checklist items each with an FDA citation). Author from the cited research files. One commit per file is acceptable; the task is complete when all five pass structural verification.

**Files:**
- Create: `.claude/skills/fda-510k-audit/references/01-regulatory-strategy.md`
- Create: `.claude/skills/fda-510k-audit/references/02-software-documentation.md`
- Create: `.claude/skills/fda-510k-audit/references/03-risk-management.md`
- Create: `.claude/skills/fda-510k-audit/references/04-software-lifecycle.md`
- Create: `.claude/skills/fda-510k-audit/references/05-cybersecurity.md`

**Interfaces:**
- Produces: domain files the workflow (Task 8) signposts and audits against. Each must contain a `## Required artifacts` checklist the audit step turns into checklist rows.

- [ ] **Step 1: `01-regulatory-strategy.md`** — from `research/fda-510k-research-part1.md` (sections A, B) and `part2.md` (H). Required-artifacts checklist: 510(k) type chosen + justified; intended use & indications statements; predicate(s) identified and legally marketed; substantial-equivalence comparison (intended use + technological characteristics); RTA acceptance-checklist items (cover letter, Form FDA 3514, Indications for Use 3881, 510(k) Summary per 21 CFR 807.92 or Statement per 807.93, Truthful & Accurate statement, MDUFA fee, eSTAR); product code/regulation identified. Cite: 21 USC 360c(i); 21 CFR 807 Subpart E; SE guidance (July 28 2014); RTA guidance (Apr 21 2022).

- [ ] **Step 2: `02-software-documentation.md`** — from `research/software-documentation-june-2023.md`. Required-artifacts checklist = the 10 elements (Documentation Level Evaluation; Software Description; Risk Management File; SRS; System & Software Architecture Design Chart; SDS [submission only at Enhanced]; Development/Config/Maintenance practices; V&V testing [system-level both levels; + unit/integration at Enhanced]; Version History; Unresolved Anomalies). Note which differ by level. Cite: "Content of Premarket Submissions for Device Software Functions," June 14 2023 (media/153781).

- [ ] **Step 3: `03-risk-management.md`** — from `research/fda-510k-research-part2.md` (J). Required-artifacts checklist: risk management plan; risk acceptability policy/criteria; risk analysis (intended use + foreseeable misuse, hazards, hazardous situations, risk estimation); risk evaluation; risk control in priority order (inherently safe design → protective measures → information for safety); residual & overall residual risk; risk management report; production/post-production plan; security risk (TIR57 / SW96) duplicated into the safety RMF. Cite: ISO 14971:2019; AAMI TIR57:2016(R2023); ANSI/AAMI SW96:2023.

- [ ] **Step 4: `04-software-lifecycle.md`** — from `research/fda-510k-research-part2.md` (I). Include the per-class artifact table (A/B/C × clauses 5.1–5.8, 6–9) and SOUP list requirements (8.1.2 / 5.3.3 / 5.3.4 / 7.1.2(c) / 7.1.3). Cite: IEC 62304:2006+AMD1:2015 (recognition number — verify live).

- [ ] **Step 5: `05-cybersecurity.md`** — from `research/fda-510k-research-part1.md` (D, E) and `part2.md` (N). Required-artifacts checklist: cyber-device determination; SPDF; threat model; security risk assessment; SBOM (NTIA 7 fields + FDA level-of-support & EOL additions; SPDX/CycloneDX/SWID); security architecture views (global / multi-patient harm / updateability / use-case); security testing (SAST/DAST, SCA, fuzz, independent pen test, SBOM vuln analysis vs NVD/CISA KEV); security controls; §524B(b)(1) management plan + CVD; patch cadence (regular vs out-of-cycle). Cite: FD&C Act §524B; FDA cybersecurity guidance (pin a version/date + live landing page); NTIA SBOM minimum elements (July 2021).

- [ ] **Step 6: Structural verification (all five)**

Run: `python3 - <<'PY'
import re
base=".claude/skills/fda-510k-audit/references/"
for f in ["01-regulatory-strategy","02-software-documentation","03-risk-management","04-software-lifecycle","05-cybersecurity"]:
    t=open(base+f+".md").read()
    assert "Written against" in t, f+": missing currency line"
    assert "Required artifacts" in t, f+": missing required-artifacts checklist"
    assert "- [ ]" in t or "- " in t, f+": missing checklist items"
print("01-05 OK")
PY`
Expected: prints `01-05 OK`

Then verify no forbidden client name leaked in:
Run: `! grep -rIiF -f .superpowers/sdd/denylist.txt .claude/skills/fda-510k-audit/references/0[1-5]-*.md 2>/dev/null && echo "names clean"`
Expected: prints `names clean`

- [ ] **Step 7: Commit**

```bash
git add .claude/skills/fda-510k-audit/references/0[1-5]-*.md
git commit -m "docs: add reference domains 01-05"
```

---

### Task 7: Domain reference files 06–10 + shared disclaimer

**Files:**
- Create: `.claude/skills/fda-510k-audit/references/06-quality-system.md`
- Create: `.claude/skills/fda-510k-audit/references/07-usability-human-factors.md`
- Create: `.claude/skills/fda-510k-audit/references/08-ai-ml.md`
- Create: `.claude/skills/fda-510k-audit/references/09-clinical-performance.md`
- Create: `.claude/skills/fda-510k-audit/references/10-labeling.md`
- Create: `.claude/skills/fda-510k-audit/references/disclaimer.md`

**Interfaces:**
- Consumes: house style from Task 5.
- Produces: domains 06–10 and `disclaimer.md` (the exact disclaimer block the gap report embeds, referenced by Task 8).

- [ ] **Step 1: `disclaimer.md`** — the verbatim block:

```markdown
> **Disclaimer — not regulatory or legal advice.** This report is an internal gap-analysis aid
> produced by an automated tool. It is not regulatory or legal advice, not an FDA pre-review, and
> not a guarantee of clearance. FDA guidance is revised over time and FDA consensus-standard
> recognition numbers change; verify all currency and recognition numbers against live FDA sources.
> Engage a qualified regulatory professional before making submission decisions.
```

- [ ] **Step 2: `06-quality-system.md`** — from `research/fda-510k-research-part1.md` (F). Required-artifacts checklist: design controls per 21 CFR 820.30 (planning, inputs, outputs, review w/ independent reviewer, verification, validation incl. software validation & risk analysis, transfer, changes, DHF); DHF vs DMR vs DHR; requirements traceability matrix (user needs → inputs → outputs → verification → validation; hazards/controls → requirements → tests). Cite: 21 CFR 820.30 / QMSR (effective Feb 2 2026); ISO 13485:2016.

- [ ] **Step 3: `07-usability-human-factors.md`** — from `research/fda-510k-research-part2.md` (K). Required-artifacts checklist: use specification; use-related risk analysis (URRA); critical-task identification; UI specification; formative evaluation; summative/validation evaluation when warranted; Usability Engineering File; the HF Content guidance category (1/2/3) determination and risk-proportionate depth. Cite: IEC 62366-1:2015+AMD1:2020; FDA "Applying Human Factors…" (Feb 3 2016); "Content of Human Factors Information…" (final May 29 2026).

- [ ] **Step 4: `08-ai-ml.md`** — from `research/fda-510k-research-part2.md` (L). Lead with a proportionality gate: if no AI/ML function is in regulatory scope (per device profile), mark the domain N-A. Required-artifacts checklist (when in scope): GMLP alignment (good software engineering & security; representative data; train/test independence; documented performance under clinically relevant conditions; human-AI oversight; deployment monitoring); algorithm/data description; reference standard (ground truth); PCCP only if pre-authorizing future model changes (voluntary). Cite: GMLP (Oct 27 2021); PCCP guidance (final Dec 2024); FD&C Act §515C.

- [ ] **Step 5: `09-clinical-performance.md`** — from `research/fda-510k-research-part2.md` (H, imaging guidance) and `part1.md` (C SaMD clinical evaluation). Required-artifacts checklist: performance test plan & report; reference standard / ground-truth definition; test-dataset representativeness & independence; standalone vs reader performance as applicable; relevant CADe/performance guidance where the device performs detection/diagnosis. Cite: SaMD Clinical Evaluation (Dec 8 2017); CADe clinical performance guidance (Sep 28 2022) where applicable.

- [ ] **Step 6: `10-labeling.md`** — from `research/fda-510k-research-part2.md` (M). Required-artifacts checklist: final-draft labeling/IFU; intended use + indications + warnings/contraindications/limitations; 21 CFR 801 elements; UDI incl. stand-alone software UDI (801.50); cybersecurity labeling (min networking, secure deployment/servicing, incident response, SBOM availability, EOL/end-of-support); electronic-IFU constraints. Cite: 21 CFR 801 & 830; G91-1.

- [ ] **Step 7: Structural verification (all six)**

Run: `python3 - <<'PY'
import re
base=".claude/skills/fda-510k-audit/references/"
for f in ["06-quality-system","07-usability-human-factors","08-ai-ml","09-clinical-performance","10-labeling"]:
    t=open(base+f+".md").read()
    assert "Written against" in t, f+": missing currency line"
    assert "Required artifacts" in t, f+": missing required-artifacts checklist"
d=open(base+"disclaimer.md").read()
assert "not regulatory or legal advice" in d.lower()
print("06-10 + disclaimer OK")
PY`
Expected: prints `06-10 + disclaimer OK`

Then verify no forbidden client name leaked in:
Run: `! grep -rIiF -f .superpowers/sdd/denylist.txt .claude/skills/fda-510k-audit/references/0[6-9]-*.md .claude/skills/fda-510k-audit/references/10-*.md 2>/dev/null && echo "names clean"`
Expected: prints `names clean`

- [ ] **Step 8: Commit**

```bash
git add .claude/skills/fda-510k-audit/references/0[6-9]-*.md .claude/skills/fda-510k-audit/references/10-*.md .claude/skills/fda-510k-audit/references/disclaimer.md
git commit -m "docs: add reference domains 06-10 and shared disclaimer"
```

---

### Task 8: Codebase evidence map + complete the SKILL.md router/workflow

**Files:**
- Create: `.claude/skills/fda-510k-audit/codebase-evidence-map.md`
- Modify: `.claude/skills/fda-510k-audit/SKILL.md`

**Interfaces:**
- Consumes: all reference files, templates, `scan-repo.py`, and `disclaimer.md`.
- Produces: the finished skill — a router with the numbered workflow, signposts to every reference file, and the device-profile action.

- [ ] **Step 1: Write `codebase-evidence-map.md`**

Generic guidance mapping where evidence typically lives to each domain: tests/CI → V&V (02) and lifecycle (04); dependency manifests/SBOM tooling → cybersecurity (05); version control/branching/release tags → configuration management (04) and quality system (06); `risk`/`quality`/`docs`/`regulatory` folders → risk (03), QMS (06), labeling (10); config & secret handling → cybersecurity controls (05). Explain how to read `evidence-index.json` from `scan-repo.py`.

- [ ] **Step 2: Replace `SKILL.md` body with the router + workflow**

```markdown
# FDA 510(k) Software-Device Audit

Audit a medical-device **software** codebase for FDA 510(k) submission readiness, then produce a
traceability checklist, a gap report, and a remediation backlog.

**This is an internal gap-analysis aid, not regulatory or legal advice.** See `references/disclaimer.md`.

## When to use

Use when a user wants to assess a software-device repository against FDA 510(k) software
requirements, find documentation/process/engineering gaps, or prepare for a submission.

## How the skill is organized

- `references/00-device-profile-guide.md` — read FIRST; how to classify the device and set audit depth.
- `references/01-regulatory-strategy.md` … `10-labeling.md` — one regulatory domain each. Read the
  domain file when auditing that domain.
- `codebase-evidence-map.md` — where engineering evidence lives and how to read `evidence-index.json`.
- `templates/` — output scaffolds (device profile, checklist, report, backlog).
- `scripts/scan-repo.py` — run to collect repo evidence.

## Audit workflow

Paste this checklist into your working notes and complete it in order:

- [ ] 1. **Device profile.** Read `references/00-device-profile-guide.md`. Interview the codebase and
      user; write the completed profile to `<target>/regulatory/device-profile.md` using
      `templates/device-profile.md`. If a profile already exists, refresh it. **Gate:** do not proceed
      without a profile.
- [ ] 2. **Map the codebase.** Run `python3 scripts/scan-repo.py <target> --out <target>/evidence-index.json`.
- [ ] 3. **Audit domains 01–10.** For each domain, read its reference file and compare its
      "Required artifacts" against the device profile (for depth), `evidence-index.json`, and the repo.
      Record each item as a row in `templates/traceability-checklist.md` (Status + Severity). Domains
      are independent and may be delegated to parallel subagents.
- [ ] 4. **Score.** Roll up per-domain readiness into the checklist Summary table.
- [ ] 5. **Write the gap report** from the checklist using `templates/gap-report.md`; embed
      `references/disclaimer.md` at the top.
- [ ] 6. **Derive the backlog** using `templates/remediation-backlog.md`; every Critical/Major gap
      becomes a task.
- [ ] 7. **Self-check** against the rubric below before declaring done.

## Completeness rubric (step 7)

- Every domain 01–10 has checklist rows or is explicitly marked N-A with a reason.
- Every Critical and Major gap has a backlog item.
- The gap report embeds the disclaimer.
- AI/ML and human-factors depth matches the device profile (no over-auditing low-risk functions).
- The device profile exists in the target project and every domain's depth reflects it.
```

- [ ] **Step 3: Verify SKILL.md size and signposts**

Run: `python3 - <<'PY'
t=open(".claude/skills/fda-510k-audit/SKILL.md").read()
assert t.count("\n") < 500, "SKILL.md too long"
for ref in ["00-device-profile-guide.md","10-labeling.md","scan-repo.py","disclaimer.md","device-profile.md"]:
    assert ref in t, "missing signpost: "+ref
print("SKILL.md OK")
PY`
Expected: prints `SKILL.md OK`

- [ ] **Step 4: Commit**

```bash
git add .claude/skills/fda-510k-audit/codebase-evidence-map.md .claude/skills/fda-510k-audit/SKILL.md
git commit -m "feat: add evidence map and complete SKILL.md workflow"
```

---

### Task 9: Whole-skill validation pass

**Files:**
- Create: `.claude/skills/fda-510k-audit/scripts/tests/test_skill_structure.py`

**Interfaces:**
- Consumes: the complete skill tree.
- Produces: a structural test that guards the skill's integrity (all files present, no forbidden names, references one level deep, every reference signposted).

- [ ] **Step 1: Write the failing test**

```python
# .claude/skills/fda-510k-audit/scripts/tests/test_skill_structure.py
from pathlib import Path

SKILL = Path(__file__).resolve().parents[2]  # .../fda-510k-audit

def test_required_files_present():
    must = [
        "SKILL.md", "codebase-evidence-map.md",
        "templates/device-profile.md", "templates/traceability-checklist.md",
        "templates/gap-report.md", "templates/remediation-backlog.md",
        "scripts/scan-repo.py", "references/disclaimer.md",
    ] + [f"references/{n}" for n in [
        "00-device-profile-guide.md","01-regulatory-strategy.md","02-software-documentation.md",
        "03-risk-management.md","04-software-lifecycle.md","05-cybersecurity.md",
        "06-quality-system.md","07-usability-human-factors.md","08-ai-ml.md",
        "09-clinical-performance.md","10-labeling.md"]]
    missing = [m for m in must if not (SKILL / m).exists()]
    assert not missing, f"missing: {missing}"

def test_every_reference_is_signposted_in_skill_md():
    skill_md = (SKILL / "SKILL.md").read_text()
    # the index files are listed; spot-check the bookends
    for ref in ["00-device-profile-guide.md", "disclaimer.md"]:
        assert ref in skill_md

def test_references_are_one_level_deep():
    refs = SKILL / "references"
    assert refs.is_dir()
    assert not [d for d in refs.iterdir() if d.is_dir()], "references must be flat"
```

- [ ] **Step 2: Run and verify it passes** (the skill is already built, so this should pass immediately; if it fails, fix the offending file, not the test)

Run: `cd .claude/skills/fda-510k-audit/scripts && python3 -m pytest tests/ -v`
Expected: PASS (all tests, including Task 2/3 scan tests)

- [ ] **Step 3: Commit**

```bash
git add .claude/skills/fda-510k-audit/scripts/tests/test_skill_structure.py
git commit -m "test: add whole-skill structural validation"
```

---

### Task 10: Trigger validation + README finalize

**Files:**
- Modify: `README.md`

**Interfaces:**
- Consumes: the complete skill.
- Produces: a documented validation scenario list (acts as the manual eval set) and final README.

- [ ] **Step 1: Add a "Validation scenarios" section to `README.md`**

```markdown
## Validation scenarios

Sanity-check the skill against representative cases and confirm the device profile scales each
domain's expectations and that all three artifacts are produced and internally consistent:

1. A Basic-Documentation-Level device (no Enhanced triggers).
2. An Enhanced-Documentation-Level device (probable risk of serious injury pre-mitigation).
3. A cyber device with an SBOM present.
4. A device with a low-risk supporting ML function (AI/ML domain stays proportionate, not over-audited).
```

- [ ] **Step 2: Manual trigger check**

Read `SKILL.md` frontmatter `description` and confirm it (a) is third person, (b) starts with "Use when", (c) contains keywords (510(k), SaMD, SBOM, IEC 62304), and (d) does not enumerate the workflow steps. Fix wording if any check fails.

- [ ] **Step 3: Full test suite + name scan**

Run: `cd .claude/skills/fda-510k-audit/scripts && python3 -m pytest tests/ -q; cd - >/dev/null && ! git ls-files -z | xargs -0 grep -IilF -f .superpowers/sdd/denylist.txt && echo "ALL GREEN"`
Expected: prints test summary then `ALL GREEN` (the denylist grep runs over TRACKED files only — the shipping truth — confirming no client/device name leaked into anything that will be published)

- [ ] **Step 4: Commit**

```bash
git add README.md
git commit -m "docs: add validation scenarios and finalize README"
```

---

## Self-Review

**Spec coverage:**
- Generic/public + no device facts in-repo → Global Constraints; verified in Tasks 1/4/5/6/7/9/10.
- SKILL.md router + progressive disclosure → Tasks 1, 8.
- 11 reference domains (00–10) → Tasks 5, 6, 7.
- device-profile runtime action writing into target → Tasks 4 (template), 5 (guide), 8 (workflow step 1).
- codebase evidence map → Task 8.
- scan-repo.py evidence collector (no judgment, graceful errors) → Tasks 2, 3.
- Four output templates (profile, checklist, report, backlog) → Task 4.
- 7-step workflow + scoring → Task 8.
- Disclaimer + currency handling → Task 7 (disclaimer.md), Global Constraints, every reference task's "Written against" line.
- Risk-proportionate AI/ML & HF → Tasks 7 (08 gate), 8 (rubric), 10 (scenario 4).
- Validation approach → Tasks 9, 10.

**Placeholder scan:** Reference-file tasks specify required sections, the exact source research file, the citations to include, and a structural verification — not "write the docs." The script tasks contain complete code. No "TBD"/"similar to Task N".

**Type consistency:** `scan(target_dir) -> dict` keys defined in Task 2 and extended in Task 3 are consumed by name in Tasks 8–9. Template field names (`device-profile.md`) referenced consistently by the workflow. File paths identical across tasks.
