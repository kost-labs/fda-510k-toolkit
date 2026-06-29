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
    result = {
        "target": resolved,
        "generated_note": GENERATED_NOTE,
        "errors": errors,
    }
    result.update(_collect(target, errors))
    return result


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
