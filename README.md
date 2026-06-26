# Website Blog Workflow

Reusable Codex workflow for:

- discovering project and publishing configuration
- generating reviewed blog briefs, drafts, and final articles
- optionally creating local static blog pages
- running the complete sequence from one Python command

The workflow does not commit, push, deploy, or publish remotely.

## Install In Codex

Add this repository as a marketplace and pin the reviewed release:

```bash
codex plugin marketplace add Yiyang91/website-blog-workflow --ref v1.0.0
```

Restart Codex, open the plugin directory, and install
**Reusable Blog Workflow**.

## One-Command Runner

```bash
python3 plugins/reusable-blog-workflow/skills/blog-workflow-runner/scripts/blog_workflow.py run \
  --project /absolute/path/to/project \
  --topic "Article topic"
```

Omit `--topic` to let the workflow recommend and select a direction. Add
`--dry-run` to inspect the Codex command and prompt without changing files. By
default, workflow outputs go under `content/blog-workflow/`; pass
`--output-root docs/blog-workflow` or another project-local path to change it.
Local website files may change only when `--publish` is explicitly supplied.

## Detailed Documentation

Start with [`WORKFLOW_DOCUMENTATION.md`](WORKFLOW_DOCUMENTATION.md) for the
complete documentation map and stage-by-stage reading order.

The primary complete workflow contract is
[`full-workflow-contract.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/references/full-workflow-contract.md).
The executable rules are split across the project-config, content, runner, and
static-publisher `SKILL.md` files. Prompt 00-12 and all review checklists are
linked from the documentation map.

The commands in this README are entry points only; they do not replace the
detailed Product Match, citation, review, audit, and publishing rules.

## Repository Layout

```text
.agents/plugins/marketplace.json
plugins/reusable-blog-workflow/
  .codex-plugin/plugin.json
  skills/
```

The plugin contains:

- `blog-workflow-runner`
- `project-config-generator`
- `generic-blog-content`
- `static-blog-publisher`

## Requirements

- Codex CLI
- Python 3.9 or newer for the one-command runner

The runner uses only the Python standard library.

## Development

Run the Python tests:

```bash
python3 -m unittest discover \
  plugins/reusable-blog-workflow/skills/blog-workflow-runner/scripts/tests
```

Validate the plugin:

```bash
python3 /path/to/plugin-creator/scripts/validate_plugin.py \
  plugins/reusable-blog-workflow
```

Create reviewed release tags from a clean, validated `main` branch.
