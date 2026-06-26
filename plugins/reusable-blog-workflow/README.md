# Reusable Blog Workflow Plugin

## One-Command Runner

```text
python3 skills/blog-workflow-runner/scripts/blog_workflow.py run \
  --project /absolute/path/to/project \
  --topic "Article topic"
```

Omit `--topic` for automatic topic recommendations. Use `--dry-run` to inspect
the plan. Outputs default to `content/blog-workflow/`; pass `--output-root` for
another project-local content directory. Local website files are changed only
when `--publish` is supplied; the workflow never commits, pushes, deploys, or
publishes remotely.

This installable Codex Plugin bundles:

- `blog-workflow-runner`
- `project-config-generator`
- `generic-blog-content`
- `static-blog-publisher`

## Full Workflow Fidelity

The content Skill preserves the original workflow's complete `B0-B7` contract:

- raw-input intake and fact/assumption separation
- one to three article variants and companion-angle retention
- audience, purpose, type, and length routing
- Product Match and claim verification before outlining
- GEO extraction and exact claim-source planning
- format-specific drafting
- eight-layer review with automatic light revision
- clean final article plus paired audit
- separate, explicitly authorized website preview

It also includes project-agnostic versions of Prompt 00-12, Topic Map and Angle
Bank templates, article/audit skeleton generation, and local package
validation. Project-specific facts and paths belong in project configuration,
not in the reusable Skill.

For a human-readable map of every rule file, stage, checklist, and output, read
[`../../WORKFLOW_DOCUMENTATION.md`](../../WORKFLOW_DOCUMENTATION.md). The
primary normative content contract is
[`skills/generic-blog-content/references/full-workflow-contract.md`](skills/generic-blog-content/references/full-workflow-contract.md).

It requires no external apps, MCP servers, build systems, or runtime
dependencies. The Skills operate on local project materials and retain their
normal approval, workflow-status, and no-auto-publish safeguards.

## Install

Add the repository as a Codex marketplace:

```text
codex plugin marketplace add Yiyang91/website-blog-workflow
```

Restart Codex, open `/plugins`, install **Reusable Blog Workflow**, and begin a
new thread. After review, a `v1.1.0` release tag can pin this fidelity update.

## Getting Started Help

Ask for a “完整指南” to see the complete three-stage workflow, or “快速开始”
to see only the shortest prompts. If you say which stage you want but forget
the Skill name or prompt, the workflow returns only that stage's prompt. When
you already provide actionable input, it starts immediately without showing a
guide.
