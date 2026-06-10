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
`--dry-run` to inspect the Codex command and prompt without changing files.
Local website files may change only when `--publish` is explicitly supplied.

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
