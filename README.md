# fda-510k-toolkit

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

## Install

This repo is a Claude Code plugin marketplace. Add it and install the plugin:

```
/plugin marketplace add rhavekost/fda-510k-toolkit
/plugin install fda-510k-audit@fda-510k-toolkit
```

Or clone it and open Claude Code in the repo to use the skill directly.

> **Renamed.** This repo was first published as `fda-501k-toolkit` (a typo). If you added that
> marketplace, remove it with `/plugin marketplace remove fda-501k-toolkit` and add it again under
> the name above. The plugin name, `fda-510k-audit`, has not changed.

## Usage

Ask Claude to audit a target project (point it at the target path). The skill first builds a
**device profile** in the target project, then audits each domain and writes the three output
artifacts (traceability checklist, gap report, remediation backlog).

## Layout

- `.claude-plugin/` — `marketplace.json` + `plugin.json` (plugin packaging)
- `skills/fda-510k-audit/` — the skill (SKILL.md, references/, templates/, scripts/)

## Validation scenarios

Sanity-check the skill against representative cases and confirm the device profile scales each
domain's expectations and that all three artifacts are produced and internally consistent:

1. A Basic-Documentation-Level device (no Enhanced triggers).
2. An Enhanced-Documentation-Level device (probable risk of serious injury pre-mitigation).
3. A cyber device with an SBOM present.
4. A device with a low-risk supporting ML function (AI/ML domain stays proportionate, not over-audited).
