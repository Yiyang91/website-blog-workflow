# Reusable Blog Workflow Plugin

## One-Command Runner

```text
python3 skills/blog-workflow-runner/scripts/blog_workflow.py run \
  --project /absolute/path/to/project \
  --topic "Article topic"
```

Omit `--topic` for automatic topic recommendations. Use `--dry-run` to inspect
the plan. Local website files are changed only when `--publish` is supplied;
the workflow never commits, pushes, deploys, or publishes remotely.

This installable Codex Plugin bundles:

- `blog-workflow-runner`
- `project-config-generator`
- `generic-blog-content`
- `static-blog-publisher`

It requires no external apps, MCP servers, build systems, or runtime
dependencies. The Skills operate on local project materials and retain their
normal approval, workflow-status, and no-auto-publish safeguards.

## Install

Add the repository as a Codex marketplace:

```text
codex plugin marketplace add Yiyang91/website-blog-workflow --ref v1.0.0
```

Restart Codex, open `/plugins`, install **Reusable Blog Workflow**, and begin a
new thread. For stable distribution, use a reviewed release tag.

## Getting Started Help

Ask for a “完整指南” to see the complete three-stage workflow, or “快速开始”
to see only the shortest prompts. If you say which stage you want but forget
the Skill name or prompt, the workflow returns only that stage's prompt. When
you already provide actionable input, it starts immediately without showing a
guide.
