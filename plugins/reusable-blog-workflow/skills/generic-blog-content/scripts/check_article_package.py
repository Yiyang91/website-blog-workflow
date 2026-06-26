#!/usr/bin/env python3
"""Validate final Blog articles and their paired workflow audits."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Optional


REQUIRED_FRONTMATTER = (
    "title",
    "description",
    "slug",
    "date",
    "updated",
    "readTime",
    "status",
)
FORBIDDEN_PUBLIC_HEADINGS = (
    "## Workflow Record",
    "## Product Match",
    "## Eight-Layer Review",
    "## Editorial Self-Check",
    "## Manual Tasks Before Publishing",
    "## Compact Internal Review",
)
UNRESOLVED_MARKERS = (
    "[CITATION NEEDED:",
    "[CLAIM CHECK:",
    "[CONFIG NEEDED:",
)


def frontmatter(text: str) -> str:
    if not text.startswith("---\n"):
        return ""
    end = text.find("\n---", 4)
    return "" if end < 0 else text[4:end]


def paired_audit(path: Path) -> Optional[Path]:
    match = re.match(r"(\d{3})-final-article-(.+)\.md$", path.name)
    if not match:
        return None
    exact = path.parent / "audits" / f"{match.group(1)}-audit-{match.group(2)}.md"
    if exact.is_file():
        return exact
    candidates = list((path.parent / "audits").glob(f"{match.group(1)}-audit-*.md"))
    return candidates[0] if len(candidates) == 1 else None


def check(path: Path) -> tuple[list[str], list[str]]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    warnings: list[str] = []
    metadata = frontmatter(text)

    if not metadata:
        errors.append("missing or unclosed YAML frontmatter")
    for field in REQUIRED_FRONTMATTER:
        if not re.search(rf"^{re.escape(field)}\s*:", metadata, re.MULTILINE):
            errors.append(f"missing frontmatter field: {field}")

    if not re.fullmatch(r"\d{3}-final-article-[a-z0-9-]+\.md", path.name):
        errors.append("filename must match 001-final-article-title.md")
    for heading in ("## FAQ", "## CTA"):
        if heading not in text:
            errors.append(f"missing required public section: {heading}")
    for heading in FORBIDDEN_PUBLIC_HEADINGS:
        if heading in text:
            errors.append(f"public article contains internal section: {heading}")
    if re.search(r"^#{3,4} Claim Card:", text, re.MULTILINE):
        errors.append("public article contains a claim card")
    for marker in UNRESOLVED_MARKERS:
        if marker in text:
            errors.append(f"public article contains unresolved marker: {marker}")

    audit = paired_audit(path)
    if audit is None:
        errors.append("paired audit was not found")
    else:
        audit_text = audit.read_text(encoding="utf-8")
        for heading in (
            "## B0 Intake Record",
            "## B1-B3 Direction Record",
            "## Product Match And Claim Verification",
            "## Eight-Layer Review",
            "## Revisions Applied",
            "## Manual Tasks Before Publishing",
        ):
            if heading not in audit_text:
                errors.append(f"paired audit missing section: {heading}")

    if "## Sources" in text:
        sources = text.split("## Sources", 1)[1]
        if re.search(r"(^|\s)/(?:Users|home|var|tmp|private|[A-Za-z0-9_.-]+/)|\.\.?/", sources):
            errors.append("public Sources contains a local or private path; move internal references to the audit")
        if re.search(r"https?://(?:www\.)?github\.com/[^)\s]+/(?:blob|tree)/", sources, re.I):
            errors.append("public Sources contains a repository source link; cite an official public product page or move implementation evidence to the audit")
        if not re.search(r"https?://|doi\.org|doi:\s*10\.", sources, re.I):
            warnings.append("Sources exists but no public URL or DOI was found")
    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path)
    args = parser.parse_args()
    error_count = 0

    for raw_path in args.paths:
        path = raw_path.expanduser().resolve()
        errors, warnings = check(path)
        print(path)
        for error in errors:
            print(f"  ERROR: {error}")
        for warning in warnings:
            print(f"  WARN: {warning}")
        if not errors and not warnings:
            print("  OK")
        error_count += len(errors)

    print(f"Summary: {error_count} error(s)")
    return 1 if error_count else 0


if __name__ == "__main__":
    raise SystemExit(main())
