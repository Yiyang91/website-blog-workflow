#!/usr/bin/env python3
"""Print a prompt from the reusable Blog prompt library."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


LIBRARY = Path(__file__).resolve().parents[1] / "references" / "prompt-library.md"
HEADING = re.compile(r"^## Prompt (\d{2}): (.+)$", re.MULTILINE)


def prompt_items(text: str) -> list[tuple[str, str, str]]:
    matches = list(HEADING.finditer(text))
    items = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        block = text[match.end():end]
        fenced = re.search(r"```text\n(.*?)\n```", block, re.DOTALL)
        items.append((match.group(1), match.group(2), fenced.group(1).strip()))
    return items


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prompt_id", nargs="?")
    parser.add_argument("--list", action="store_true")
    args = parser.parse_args()
    items = prompt_items(LIBRARY.read_text(encoding="utf-8"))

    if args.list:
        for prompt_id, title, _ in items:
            print(f"{prompt_id}: {title}")
        return 0
    if not args.prompt_id:
        raise SystemExit("provide a prompt id or use --list")

    aliases = {"start": "00", "run": "00", "full": "00", "website": "12"}
    wanted = aliases.get(args.prompt_id.lower(), args.prompt_id.zfill(2))
    for prompt_id, _, prompt in items:
        if prompt_id == wanted:
            print(prompt)
            return 0
    raise SystemExit(f"prompt not found: {wanted}")


if __name__ == "__main__":
    raise SystemExit(main())
