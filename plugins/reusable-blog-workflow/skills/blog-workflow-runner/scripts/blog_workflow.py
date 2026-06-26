#!/usr/bin/env python3
"""Run the reusable blog workflow through the local Codex CLI."""

from __future__ import annotations

import argparse
import os
import shlex
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Iterable, List, Optional, Union


BLOCKED_MARKERS = (
    "Status: BLOCKED",
    "Status: PROVISIONAL",
    "overall status: blocked",
    "overall status: provisional",
)


def existing_dir(value: str) -> Path:
    path = Path(value).expanduser().resolve()
    if not path.is_dir():
        raise argparse.ArgumentTypeError("project directory does not exist: %s" % path)
    return path


def existing_file(value: str) -> Path:
    path = Path(value).expanduser().resolve()
    if not path.is_file():
        raise argparse.ArgumentTypeError("file does not exist: %s" % path)
    return path


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(
        description="Run the reusable blog workflow with the local Codex CLI."
    )
    result.add_argument(
        "action",
        choices=("onboard", "article", "publish", "run"),
        help="workflow stage to execute",
    )
    result.add_argument("--project", required=True, type=existing_dir)
    result.add_argument(
        "--output-root",
        default="content/blog-workflow",
        help=(
            "project-local workflow output directory, or an absolute path inside "
            "the project (default: content/blog-workflow)"
        ),
    )
    result.add_argument("--topic", help="article topic; omit to request recommendations")
    result.add_argument("--goal", help="optional article goal")
    result.add_argument("--reader", help="optional target reader")
    result.add_argument("--project-config", type=existing_file)
    result.add_argument("--publishing-config", type=existing_file)
    result.add_argument("--final-article", type=existing_file)
    result.add_argument(
        "--publish",
        action="store_true",
        help="authorize local website-file creation during the run action",
    )
    result.add_argument(
        "--dry-run",
        action="store_true",
        help="print the command and prompt without running Codex",
    )
    result.add_argument("--model", help="optional Codex model override")
    result.add_argument(
        "--codex-bin",
        default=os.environ.get("CODEX_BIN", "codex"),
        help="Codex executable (default: CODEX_BIN or codex)",
    )
    result.add_argument(
        "--sandbox",
        choices=("read-only", "workspace-write"),
        default="workspace-write",
        help="Codex sandbox mode",
    )
    return result


def skill_root() -> Path:
    return Path(__file__).resolve().parents[2]


def skill_file(name: str) -> Path:
    path = skill_root() / name / "SKILL.md"
    if not path.is_file():
        raise RuntimeError("required Skill is missing: %s" % path)
    return path


def workflow_root(
    project: Path, output_root: Union[str, Path] = "content/blog-workflow"
) -> Path:
    root = Path(output_root).expanduser()
    if not root.is_absolute():
        root = project / root
    return root.resolve()


def default_project_config(
    project: Path, output_root: Union[str, Path] = "content/blog-workflow"
) -> Path:
    return workflow_root(project, output_root) / "project-config.md"


def default_publishing_config(
    project: Path, output_root: Union[str, Path] = "content/blog-workflow"
) -> Path:
    return workflow_root(project, output_root) / "publishing-config.md"


def latest_final_article(
    project: Path, output_root: Union[str, Path] = "content/blog-workflow"
) -> Optional[Path]:
    test_root = workflow_root(project, output_root)
    candidates = sorted(
        test_root.glob("test-[0-9][0-9][0-9]-*/final-*.md"),
        key=lambda path: path.stat().st_mtime,
        reverse=True,
    )
    return candidates[0] if candidates else None


def quoted(path: Path) -> str:
    return str(path)


def base_rules(project: Path, output_root: Path) -> str:
    return f"""
Project root: {quoted(project)}
Workflow output root: {quoted(output_root)}

Automation rules:
- Work only inside the project root.
- Do not commit, push, deploy, or publish remotely.
- Do not overwrite existing outputs.
- Preserve unsupported-fact, citation, product-claim, and human-review gates.
- Keep workflow outputs inside the workflow output root above; do not write
  them to live website paths.
- Put project-level onboarding outputs directly under the workflow output root.
- Put each article run in a new flat test-NNN-topic-slug/ folder under the
  workflow output root.
- In an article run, use brief-, draft-, audit-, and final- filename prefixes.
- Create a paired audit for every complete article run; keep low-risk audits
  compact and expand them when the workflow requires detailed claim cards.
- Finish the requested stages end to end unless a genuine BLOCKED or
  PROVISIONAL gate requires human input.
""".strip()


def onboard_prompt(args: argparse.Namespace) -> str:
    output_root = workflow_root(args.project, args.output_root)
    return f"""
Read and follow this Skill exactly:
{quoted(skill_file("project-config-generator"))}

{base_rules(args.project, output_root)}

Inspect the project and create or validate the onboarding outputs. Create:
- {quoted(output_root / "project-config.md")}
- {quoted(output_root / "source-inventory.md")}
- {quoted(output_root / "workflow-status.md")}
- {quoted(output_root / "publishing-config.md")} only if a real website target is clearly
  available

Do not write an article and do not modify website files.
""".strip()


def article_prompt(args: argparse.Namespace, config: Path) -> str:
    output_root = workflow_root(args.project, args.output_root)
    topic = args.topic or "I do not have a topic yet. Recommend distinct directions and select the strongest responsible direction."
    return f"""
Read and follow this Skill exactly:
{quoted(skill_file("generic-blog-content"))}

{base_rules(args.project, output_root)}

Project config: {quoted(config)}
Topic: {topic}
Goal: {args.goal or "Infer from the project and topic when safe."}
Reader: {args.reader or "Use the configured audience and choose the most relevant segment."}

Create a complete article run: brief, full draft, required review, and clean
final article. Preserve B0-B6, run Product Match before outlining, run all
eight review layers, apply one light revision pass, and create the paired audit.
Run the Skill's local article-package validator on the completed output. Make
reversible editorial choices automatically. Stop only for missing or
conflicting information that the Skill classifies as BLOCKED or PROVISIONAL.
Do not modify website files.
""".strip()


def publish_prompt(
    args: argparse.Namespace, publishing_config: Path, final_article: Path
) -> str:
    output_root = workflow_root(args.project, args.output_root)
    return f"""
Read and follow this Skill exactly:
{quoted(skill_file("static-blog-publisher"))}

{base_rules(args.project, output_root)}

Publishing config: {quoted(publishing_config)}
Final article: {quoted(final_article)}

The user explicitly authorized local website-file generation for this command.
Create the configured static article page and index update, plus navigation
only when the config explicitly requires it. Validate the local outputs. Do
not commit, push, deploy, or publish remotely.
""".strip()


def run_prompt(args: argparse.Namespace) -> str:
    output_root = workflow_root(args.project, args.output_root)
    publish_text = ""
    if args.publish:
        publish_text = f"""

After a READY final article exists, read and follow:
{quoted(skill_file("static-blog-publisher"))}

Use the generated publishing config and final article to create configured
local website files. The user explicitly authorized this with --publish.
"""
    else:
        publish_text = """

Stop after the clean final article. Do not modify website files because
--publish was not supplied.
"""

    topic = args.topic or "I do not have a topic yet. Recommend distinct directions and select the strongest responsible direction."
    return f"""
Run the reusable blog workflow in sequence.

First read and follow:
{quoted(skill_file("project-config-generator"))}

Then read and follow:
{quoted(skill_file("generic-blog-content"))}

{base_rules(args.project, output_root)}

1. Inspect or validate the project onboarding files under {quoted(output_root)}.
2. Use the resulting project config to create one complete B0-B6 article run.
3. Topic: {topic}
4. Goal: {args.goal or "Infer from the project and topic when safe."}
5. Reader: {args.reader or "Use the configured audience and choose the most relevant segment."}

When onboarding files already exist, validate and reuse them instead of
overwriting them. Make reversible editorial choices automatically. Stop only
for a genuine BLOCKED or PROVISIONAL gate. Run Product Match before outlining,
run all eight review layers, apply one light revision pass, create a paired
audit, and validate the local article package.
{publish_text}
""".strip()


def resolve_inputs(args: argparse.Namespace) -> str:
    if args.action == "onboard":
        return onboard_prompt(args)

    if args.action == "article":
        config = args.project_config or default_project_config(args.project, args.output_root)
        if not config.is_file():
            raise RuntimeError(
                "project config not found; run onboard first or pass --project-config: %s"
                % config
            )
        return article_prompt(args, config)

    if args.action == "publish":
        publishing_config = (
            args.publishing_config or default_publishing_config(args.project, args.output_root)
        )
        final_article = args.final_article or latest_final_article(args.project, args.output_root)
        if not publishing_config.is_file():
            raise RuntimeError(
                "publishing config not found; pass --publishing-config: %s"
                % publishing_config
            )
        if final_article is None or not final_article.is_file():
            raise RuntimeError(
                "final article not found; pass --final-article or generate one first"
            )
        return publish_prompt(args, publishing_config, final_article)

    return run_prompt(args)


def codex_command(args: argparse.Namespace) -> List[str]:
    command = [
        args.codex_bin,
        "exec",
        "-C",
        str(args.project),
        "--sandbox",
        args.sandbox,
        "--color",
        "never",
        "-",
    ]
    if args.model:
        command[2:2] = ["--model", args.model]
    return command


def print_dry_run(command: Iterable[str], prompt: str) -> None:
    print("Command:")
    print(" ".join(shlex.quote(part) for part in command))
    print("\nPrompt:\n")
    print(prompt)


def run_codex(command: List[str], prompt: str) -> int:
    executable = command[0]
    if shutil.which(executable) is None and not Path(executable).is_file():
        raise RuntimeError(
            "Codex CLI not found. Install or locate it, then pass --codex-bin."
        )

    completed = subprocess.run(
        command,
        input=prompt,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    output = completed.stdout or ""
    print(output, end="" if output.endswith("\n") else "\n")
    if completed.returncode:
        return completed.returncode

    lowered = output.lower()
    if any(marker.lower() in lowered for marker in BLOCKED_MARKERS):
        print(
            "Workflow paused at a human-review gate. Resolve the reported "
            "items, then rerun the same command.",
            file=sys.stderr,
        )
        return 2
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    args = parser().parse_args(argv)
    if args.publish and args.action != "run":
        raise RuntimeError("--publish is valid only with the run action")
    prompt = resolve_inputs(args)
    command = codex_command(args)
    if args.dry_run:
        print_dry_run(command, prompt)
        return 0
    return run_codex(command, prompt)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except RuntimeError as error:
        print("Error: %s" % error, file=sys.stderr)
        raise SystemExit(1)
