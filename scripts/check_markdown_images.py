#!/usr/bin/env python
"""Vérifie que les images Markdown locales existent et sont des PNG valides."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMAGE_PATTERN = re.compile(r"!\[[^\]]*\]\((?!https?://)([^)]+)\)")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    errors: list[str] = []
    checked = 0
    for markdown in ROOT.rglob("*.md"):
        if any(part in {".git", ".venv"} for part in markdown.parts):
            continue
        text = markdown.read_text(encoding="utf-8")
        mermaid_fences = text.count("```mermaid")
        if mermaid_fences:
            closing_fences = text.count("\n```\n")
            if closing_fences < mermaid_fences:
                errors.append(f"{markdown.relative_to(ROOT)} : bloc Mermaid non fermé")
        for match in IMAGE_PATTERN.finditer(text):
            raw_target = match.group(1).strip().replace("%20", " ")
            target = (markdown.parent / raw_target).resolve()
            checked += 1
            if not target.is_file():
                errors.append(f"{markdown.relative_to(ROOT)} : image absente {raw_target}")
                continue
            if target.suffix.lower() == ".png" and target.read_bytes()[:8] != PNG_SIGNATURE:
                errors.append(f"{markdown.relative_to(ROOT)} : PNG invalide {raw_target}")
    if errors:
        print("\n".join(errors))
        return 1
    print(f"{checked} références d’images locales vérifiées.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
