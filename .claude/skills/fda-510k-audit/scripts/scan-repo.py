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
