---
name: blog-workflow-runner
description: Run the reusable blog workflow from one Python command, including project onboarding, article generation, and optional static-site publishing through the existing project-config-generator, generic-blog-content, and static-blog-publisher Skills. Use when the user wants a one-click generator, command-line automation, or a dry-run preview of the complete workflow.
---

# Blog Workflow Runner

Use `scripts/blog_workflow.py` as the deterministic entry point for the
reusable blog workflow. The script delegates project judgment and writing to
Codex while enforcing stage order, explicit publishing authorization, output
location conventions, and failure handling.

## Quick Start

Generate project configuration and a complete article:

```bash
python3 scripts/blog_workflow.py run \
  --project /absolute/path/to/project \
  --topic "Article topic"
```

Let the workflow recommend and select a topic:

```bash
python3 scripts/blog_workflow.py run \
  --project /absolute/path/to/project
```

Preview the generated command and instructions without changing files:

```bash
python3 scripts/blog_workflow.py run \
  --project /absolute/path/to/project \
  --topic "Article topic" \
  --dry-run
```

Workflow outputs default to `content/blog-workflow/`. Pass
`--output-root docs/blog-workflow` or another project-local path when a project
uses a different content workspace.

Add `--publish` only when the user explicitly authorizes local website-file
creation. The workflow never commits, pushes, deploys, or publishes remotely.

## Actions

- `onboard`: inspect the project and create project-level configuration under
  the configured output root.
- `article`: use an existing project config to create one complete article run
  under a new `test-NNN-topic/` folder in the configured output root.
- `publish`: convert an existing final article into configured local static
  website files.
- `run`: perform onboarding when needed, then create a complete article;
  include local static publishing only with `--publish`.

## Required Behavior

1. Run the script from this Skill's `scripts/` directory or pass its absolute
   path.
2. Require an existing project directory.
3. Use the canonical Skill instructions from the same repository as the
   script.
4. Preserve all missing-information and claim gates in the delegated Skills.
5. Preserve the complete B0-B6 content contract, all eight review layers, and
   the paired final-article/audit output.
6. Run the content package validator when local outputs are available.
7. Do not overwrite existing workflow or website outputs.
8. Stop with a nonzero status when Codex fails or reports a blocked stage.
9. Keep `--dry-run` free of file changes.
10. Require explicit `--publish` authorization before website files may change.

## Resource Loading

- Run `scripts/blog_workflow.py --help` for all command options.
- Run `python3 -m unittest discover scripts/tests` after modifying the runner.
- Read the three delegated Skills only when changing prompt contracts or stage
  behavior.
