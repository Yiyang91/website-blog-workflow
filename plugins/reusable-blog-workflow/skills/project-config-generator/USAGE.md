# Project Config Generator — Usage Guide

## What this Skill does

This Skill creates project configs from project materials.

It reads available docs and generates:

- `project-config.md`
- `publishing-config.md`, when a website or publishing target exists
- source inventory
- consolidated workflow-status report

It does not write blog articles or publish websites.

## When to use

Use this Skill when:

- starting a new project
- moving the blog workflow to another project
- project files changed
- source-of-truth files changed
- publishing structure changed

Regenerate candidate configs and review the differences. Do not replace an
existing config unless the user explicitly requests it.

## Required inputs

Minimum:

- project root path
- known source folders or docs
- intended content goal

Optional:

- website root
- brand notes
- product docs
- research docs
- claim boundary notes
- deployment notes

Also identify the desired output directory and any paths that must not be read
or changed. A publishing config is generated only when a real website or
publishing target exists.

## Prompt to use

The most reliable trigger is the explicit Skill name:

```text
$project-config-generator

Project root:
[path]

Project materials to inspect:
[list folders/files]

Goal:
Create configs for blog content generation and static blog publishing.

Please generate:
1. project config
2. publishing config, if website exists
3. source inventory
4. consolidated workflow-status report

Do not write articles.
Do not publish anything.
Do not push to GitHub.
```

Codex may also select this Skill automatically when a request clearly asks to
inspect project materials and generate content or publishing configs. Explicit
invocation is recommended for first-time project discovery.

## When Information Is Missing

The Skill reports `READY`, `PROVISIONAL`, or `BLOCKED`.

- `BLOCKED` pauses config generation when authorized roots, required sources,
  high-risk facts, or output decisions are missing.
- `PROVISIONAL` offers a safe operational default, such as a new report path,
  but waits for your approval before using it.
- After you answer, the Skill validates the information and resumes from the
  paused stage.

The reminder identifies the missing field, why it matters, what to provide,
safe default if any, impact, confidence, and resume point.

Every result also includes `Next action`: either an exact reply template or the
next `$skill-name` prompt. A status such as `PROVISIONAL` is never the final
instruction by itself.

Citation style is automatic and does not require approval:

`inline descriptive links plus a final Sources section`

## Generator Config

`config.example.md` configures this Skill's discovery scope and output paths.
It is separate from the content and publishing configs the Skill generates.

Copy it to a project-owned location, fill the required fields, and pass its path
to Codex. Existing target configs are never modified unless explicitly asked.

## Required And Optional Fields

Required generator fields:

- `project_material_paths`
- `output_directory`
- `content_config_output_path`
- `source_inventory_output_path`
- `workflow_status_output_path`
- `generate_publishing_config`
- `existing_config_policy`

Required when `generate_publishing_config` is `yes`:

- `publishing_config_output_path`
- at least one website or publishing-target path in `project_material_paths`

Optional:

- `known_primary_source_paths`
- `excluded_paths`
- `preferred_path_defaults`
- `additional_required_fields`
- `notes`

## Prompt With A Generator Config

```text
Use the project-config-generator Skill.

Generator config:
content/config-generator.md

Inspect only the configured project materials. Create a content project config,
a publishing config if a real website target exists, a source inventory,
and one consolidated workflow-status report.

Do not modify existing configs, website files, or blog drafts. Do not write an
article, push, deploy, or publish.
```

## Example: New Project

```text
Use project-config-generator to onboard this project to the reusable blog
workflow.

Inspect:
- README.md
- docs/product/
- docs/brand/
- research/
- site/

Write new generated config and report files under content/config/.
Treat product docs as candidate primary sources, but verify their status.
Mark every missing or inferred field with confidence and required follow-up.
Do not modify the website.
```

## Example: Feelune

```text
Use project-config-generator with the approved Feelune project folders and
source-of-truth documents listed in the generator config.

Generate new candidate configs and reports only. Do not replace existing
configs, write blog content, modify website files, or publish.
```

Feelune is an optional example consumer. No Feelune-specific fact belongs in
the reusable Skill or templates.

## Expected Outputs

- content project config for `generic-blog-content`
- publishing config for `static-blog-publisher`, when applicable
- source inventory with authority and confidence
- workflow-status report with validation and exact human-review sections

Missing facts remain visibly marked. A generated config may be provisional and
must be reviewed before downstream use.

## Review Before Use

Check:

- project identity, audience, voice, and positioning
- source-of-truth designations
- claim boundaries and forbidden claims
- all output paths
- canonical URL and preview command
- internal-link targets
- confidence ratings and unresolved conflicts
- whether website and deployment assumptions are absent

Only approve downstream use when required fields are confirmed or consciously
accepted as safe operational defaults.

## Never Automatic

The Skill never automatically:

- writes blog articles
- edits or publishes website pages
- modifies existing configs without explicit instruction
- invents high-risk product facts
- treats derived summaries as primary truth
- commits or pushes to GitHub
- deploys or publishes

## Current Limitations

- It only reports what supplied, authorized project materials support.
- It cannot recover undocumented product truth, canonical domains, or
  deployment procedures.
- It does not validate external systems or logged-in CMS settings unless a
  separate authorized tool and request provide that access.
- It creates candidate Markdown configs and reports, not application settings
  inside a CMS or hosting platform.
- Low-confidence and missing fields still require human confirmation.
