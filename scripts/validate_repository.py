#!/usr/bin/env python3
"""Validate SV-GTM structure and scan tracked public text for obvious private data."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = {
    "sv-gtm": ROOT / "sv-gtm" / "SKILL.md",
    "sv-gtm-business-case": ROOT / "sv-gtm-business-case" / "SKILL.md",
}
REQUIRED = [
    ROOT / "README.md",
    ROOT / "LICENSE",
    ROOT / "CONTRIBUTING.md",
    ROOT / "CODE_OF_CONDUCT.md",
    ROOT / "SECURITY.md",
    *SKILLS.values(),
    ROOT / "sv-gtm" / "agents" / "openai.yaml",
    ROOT / "sv-gtm-business-case" / "agents" / "openai.yaml",
    ROOT / "sv-gtm-business-case" / "assets" / "sv-gtm-business-case-template.xlsx",
    ROOT / "sv-gtm-business-case" / "references" / "input-schema.json",
    ROOT / "sv-gtm-business-case" / "references" / "output-schema.json",
    ROOT / "sv-gtm-business-case" / "references" / "schema-field-glossary-zh-CN.md",
]

DENY_PATTERNS = {
    "private brand or local account name": re.compile("徕" + "芬|lai" + "fen", re.I),
    "absolute local user path": re.compile(r"/(?:Users|home)/[^/\s]+/"),
    "private document URL": re.compile(r"(?:feishu|larksuite|doubao)\.(?:cn|com)", re.I),
    "credential-like value": re.compile(
        r"(?:gh[opusr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|BEGIN (?:RSA|OPENSSH|EC) PRIVATE KEY)",
        re.I,
    ),
}

TEXT_SUFFIXES = {"", ".md", ".yaml", ".yml", ".json", ".py", ".txt", ".svg"}


def tracked_files() -> list[Path]:
    try:
        result = subprocess.run(
            ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        return [ROOT / line for line in result.stdout.splitlines() if line]
    except (subprocess.CalledProcessError, FileNotFoundError):
        return [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]


def validate_skill_frontmatter(skill_name: str, skill_path: Path, errors: list[str]) -> None:
    text = skill_path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    if not match:
        errors.append(f"{skill_path.relative_to(ROOT)} has no valid YAML frontmatter block")
        return
    frontmatter = match.group(1)
    keys = [line.split(":", 1)[0].strip() for line in frontmatter.splitlines() if ":" in line]
    if keys != ["name", "description"]:
        errors.append(f"{skill_path.relative_to(ROOT)} frontmatter keys must be name, description; got {keys}")
    if not re.search(rf"^name:\s*{re.escape(skill_name)}\s*$", frontmatter, re.M):
        errors.append(f"{skill_path.relative_to(ROOT)} name must be {skill_name}")


def main() -> int:
    errors: list[str] = []
    for path in REQUIRED:
        if not path.is_file():
            errors.append(f"missing required file: {path.relative_to(ROOT)}")

    for skill_name, skill_path in SKILLS.items():
        if skill_path.is_file():
            validate_skill_frontmatter(skill_name, skill_path, errors)

    for path in tracked_files():
        if path.suffix.lower() not in TEXT_SUFFIXES or not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for label, pattern in DENY_PATTERNS.items():
            if pattern.search(text):
                errors.append(f"{path.relative_to(ROOT)}: matched {label}")

    if errors:
        print("Repository validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print("Repository structure, Skill frontmatter, and privacy scan passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
