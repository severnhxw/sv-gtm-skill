#!/usr/bin/env python3
"""Validate SV-GTM structure and scan tracked public text for obvious private data."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "sv-gtm" / "SKILL.md"
REQUIRED = [
    ROOT / "README.md",
    ROOT / "LICENSE",
    ROOT / "CONTRIBUTING.md",
    ROOT / "CODE_OF_CONDUCT.md",
    ROOT / "SECURITY.md",
    SKILL,
    ROOT / "sv-gtm" / "agents" / "openai.yaml",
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


def validate_skill_frontmatter(errors: list[str]) -> None:
    text = SKILL.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    if not match:
        errors.append("sv-gtm/SKILL.md has no valid YAML frontmatter block")
        return
    frontmatter = match.group(1)
    keys = [line.split(":", 1)[0].strip() for line in frontmatter.splitlines() if ":" in line]
    if keys != ["name", "description"]:
        errors.append(f"SKILL.md frontmatter keys must be name, description; got {keys}")
    if not re.search(r"^name:\s*sv-gtm\s*$", frontmatter, re.M):
        errors.append("SKILL.md name must be sv-gtm")


def main() -> int:
    errors: list[str] = []
    for path in REQUIRED:
        if not path.is_file():
            errors.append(f"missing required file: {path.relative_to(ROOT)}")

    if SKILL.is_file():
        validate_skill_frontmatter(errors)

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
