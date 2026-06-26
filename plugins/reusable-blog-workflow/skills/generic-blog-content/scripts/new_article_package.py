#!/usr/bin/env python3
"""Create a non-overwriting final-article and audit skeleton pair."""

from __future__ import annotations

import argparse
import re
from datetime import date
from pathlib import Path


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower())
    return re.sub(r"-+", "-", slug).strip("-") or "untitled"


def next_id(output_dir: Path) -> str:
    highest = 0
    for path in output_dir.glob("[0-9][0-9][0-9]-final-article-*.md"):
        highest = max(highest, int(path.name[:3]))
    return f"{highest + 1:03d}"


def final_content(title: str, slug: str, today: str) -> str:
    return f"""---
title: "{title}"
description: ""
slug: "{slug}"
date: "{today}"
updated: "{today}"
readTime: ""
status: "draft"
---

# {title}

[Write the public article here.]

## FAQ

### [Reader question]

[Direct answer.]

## CTA

[Configured next step.]

## Sources

[Include only when public, reader-accessible sources are used. Do not list local filesystem paths or private project paths here; keep those in the paired audit.]
"""


def audit_content(article_id: str, title: str, article_type: str, final_name: str) -> str:
    return f"""# Article Audit: {title}

- Article ID: BA-{article_id}
- Final article: `../{final_name}`
- Article type: {article_type}
- Audit depth: compact
- Status: draft

## B0 Intake Record

- Raw input:
- User-supplied facts:
- Assumptions:
- Minimum missing information:
- Safe default path:

## B1-B3 Direction Record

- Alternative directions:
- Selected direction and rationale:
- Primary and secondary readers:
- Search intent:
- GEO answer target:
- Article type and variant:
- Companion variants:
- Length and rationale:
- Citation level:
- Visual plan:

## Product Match And Claim Verification

- Match status:
- Mention decision:
- Claims allowed:
- Claims allowed with caveat:
- Claims unresolved:
- Claims forbidden:
- Safe wording:
- CTA guidance:

## Eight-Layer Review

- GEO:
- SEO:
- Audience / format / length:
- Readability:
- Source quality / citation readiness:
- Claim boundary:
- Visual decision / image QA:
- Editorial self-check:

## Revisions Applied

-

## Manual Tasks Before Publishing

-
"""


def write_new(path: Path, content: str) -> None:
    if path.exists():
        raise SystemExit(f"Refusing to overwrite existing file: {path}")
    path.write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--title", required=True)
    parser.add_argument("--type", default="Pain Point Article")
    parser.add_argument("--id", dest="article_id")
    parser.add_argument("--no-audit", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    output_dir = args.output_dir.expanduser().resolve()
    article_id = args.article_id or next_id(output_dir)
    if not re.fullmatch(r"\d{3}", article_id):
        raise SystemExit("--id must be a three-digit number, for example 002")

    slug = slugify(args.title)
    final_path = output_dir / f"{article_id}-final-article-{slug}.md"
    audit_path = output_dir / "audits" / f"{article_id}-audit-{slug}.md"

    if args.dry_run:
        print(f"Would create final article: {final_path}")
        if not args.no_audit:
            print(f"Would create audit: {audit_path}")
        return 0

    output_dir.mkdir(parents=True, exist_ok=True)
    today = date.today().isoformat()
    write_new(final_path, final_content(args.title, slug, today))
    print(f"Created final article: {final_path}")

    if not args.no_audit:
        audit_path.parent.mkdir(parents=True, exist_ok=True)
        write_new(
            audit_path,
            audit_content(article_id, args.title, args.type, final_path.name),
        )
        print(f"Created audit: {audit_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
