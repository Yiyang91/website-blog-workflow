---
name: project-config-generator
description: Inspect supplied project folders and documents to create project-agnostic configuration for generic-blog-content and static-blog-publisher, plus a source inventory and consolidated workflow-status report. Use when onboarding a project to the reusable blog workflow without writing articles or publishing, or when the user asks how to start or use the reusable blog workflow.
---

# Project Config Generator

Create evidence-traceable configuration for the reusable blog Skills. Do not
assume a particular project, product, repository structure, website framework,
or deployment system.

## Usage Help Trigger

Evaluate help intent before any workflow stage.

Enter help routing when the user asks how to use, start, prompt, or understand
this Skill or the reusable blog workflow, forgets a Skill name or required
prompt, or names a workflow Skill without actionable stage input. Recognize
phrases such as `how to use`, `how do I start`, `what prompt`, `getting
started`, `I don't know how to use this`, `怎么使用`, `怎么开始`,
`如何提问`, `不会用`, `使用教程`, `需要什么 prompt`, `忘了 Skill
名字`, and equivalent wording.

Route the help response as follows:

1. **Full guide requested:** If the user asks for a full, complete, detailed,
   or three-stage explanation, read `GETTING_STARTED.md` and output it in
   full.
2. **Quick guide requested:** If the user asks for a short, simple, quick, or
   minimal prompt guide, read `QUICK_START.md` and output it in full.
3. **Stage is clear but prompt is missing:** Output only the matching short
   prompt from `QUICK_START.md`:
   - configuring or onboarding a project -> stage 1
   - generating topics or an article -> stage 2
   - creating the website page or publishing locally -> stage 3
4. **Help intent is clear but desired detail and stage are both unclear:** Ask
   exactly:

   ```text
   你需要哪一种使用说明？

   1. 完整指南：介绍三个阶段、自动产物和完整使用流程
   2. 快速开始：只提供每个阶段所需的最短 Prompt
   3. 直接开始：告诉我你要配置项目、生成文章还是生成网站页面
   ```

In any help response:

- Do not inspect the project, create files, or start a workflow stage.
- Do not ask the user to list workflow-generated artifacts, analysis
  dimensions, naming rules, or review steps; those are automatic.
- Do not force the user to remember a Skill name. Supply it in the prompt.

Do not enter help routing when the user already supplies enough actionable
input for a stage:

- A project root or authorized project materials starts
  `project-config-generator`.
- A project config plus a topic, or a project config plus “I do not have a
  topic yet,” starts `generic-blog-content`.
- A publishing config plus a final article starts `static-blog-publisher`.

When sufficient input exists, execute the relevant Skill directly without
showing or offering either guide.

## Inputs

The user may provide any combination of:

- project folders
- README files
- website files
- product docs
- brand notes
- research docs
- content strategy docs
- existing blog drafts
- source-of-truth docs

Before inspecting broadly, confirm the user-authorized roots and intended
output paths. Read project-local instruction files that govern those roots.

## Boundaries

- Do not write blog articles or article drafts.
- Do not create, edit, or publish website pages.
- Do not commit, push to GitHub, deploy, or publish.
- Do not modify an existing project or publishing config unless explicitly
  asked.
- Do not make unsupported product claims.
- Do not guess missing high-risk facts such as product capabilities, outcomes,
  prices, legal claims, health claims, canonical domains, or deployment steps.
- Do not treat a generated summary as source of truth unless each material
  statement cites a primary source.
- Do not treat existing blog drafts or marketing copy as authoritative product
  truth unless the project explicitly designates them as such.
- Do not overwrite output files without explicit approval.

## Missing Information Gate

Run this gate before every PCG stage:

- `READY`: Required scope, evidence, and output decisions for the stage are
  confirmed.
- `PROVISIONAL`: Only a safe operational default is missing, such as a new
  non-live report directory. Explain it and wait for user approval.
- `BLOCKED`: A required source, authorized root, output decision, high-risk
  project fact, or publishing fact is missing or conflicting. Stop.

When paused, report the field, why it is needed, what the user must provide,
safe default or `none`, unresolved impact, confidence, and resume stage. Ask the
minimum necessary questions. Do not create downstream configs while blocked.

After the user supplies information, validate it and resume at the paused PCG
stage. Preserve completed source inventory work when it remains valid.

Every status or validation response must end with `Next action`. Give one exact
reply the user can send, or the next `$skill-name` prompt. Never report only
that a config is provisional or ready.

## PCG-0 Scope And Output Check

1. Identify the authorized input roots and files.
2. Identify where new config and report files should be written.
3. Check whether target output files already exist.
4. Confirm whether content config, publishing config, or both are requested.
5. If a website or publishing target is present, include publishing discovery.

If output locations are missing, propose safe project-local documentation paths
and ask for approval before writing. Never modify an existing config by
default.

Set `BLOCKED` when authorized roots, intended config outputs, or the requested
config type are unknown. A proposed output directory is `PROVISIONAL` until the
user accepts it.

## PCG-1 Project Discovery

Use `checklists/project-discovery-checklist.md`.

Inspect supplied materials with targeted search before broad reading. Identify:

- project name
- project type
- target audience
- brand voice
- positioning summary
- product and source-of-truth paths
- research paths
- claim boundary paths
- brief, draft, final, audit, and published-log paths
- default CTA
- forbidden claims
- preferred article types
- internal link targets

For each value record:

- proposed value
- source path and section
- source class: primary, secondary, draft, or inferred
- status: confirmed, provisional, or missing
- confidence: high, medium, or low
- notes or conflicts

Prefer explicit project policy and maintained product documentation over README
summaries, marketing copy, drafts, or code inference.

When recording paths inside generated configs and inventories, prefer
project-relative paths for files under the authorized project root. Use absolute
paths only for user-authorized inputs outside the project root or when the user
explicitly requests absolute paths. Never put local machine-specific absolute
paths into public article output.

## PCG-2 Source Inventory

Use `templates/source-inventory-template.md` and
`checklists/source-quality-checklist.md`.

Inventory only sources relevant to content truth, research, claims, brand,
publishing, and prior content. Classify each source by:

- purpose
- authority
- freshness
- primary or derived status
- fields it can support
- limitations
- confidence

Do not promote a derived summary to primary-source status. When a summary cites
primary sources, preserve both the summary path and the underlying citations.

## PCG-3 Claim Boundary Discovery

Use `checklists/claim-boundary-checklist.md`.

Identify approved claims, forbidden claims, sensitive topics, required
qualifiers, product limitations, regulated domains, comparative claims, and
stale or conflicting statements.

If no authoritative claim boundary exists:

- mark `claim_boundary_paths` as missing
- propose a safe location for a future boundary document
- populate `forbidden_claims` only with explicit user rules or clearly
  documented prohibitions
- do not invent approved claims
- flag product-claim use as blocked or provisional

Treat missing product authority or claim boundaries as `BLOCKED` for approving
a content config that permits product claims. The Skill may still inventory
sources and export a workflow-status report.

## PCG-4 Content Config Generation

Create a new content config with
`templates/project-config-template.md`. It must be consumable by
`generic-blog-content` and identify:

- `project_name`
- `project_type`
- `target_audience`
- `brand_voice`
- `positioning_summary`
- `product_source_paths`
- `research_source_paths`
- `claim_boundary_paths`
- `brief_output_path`
- `draft_output_path`
- `final_output_path`
- `audit_output_path`
- `published_log_path`
- `default_cta`
- `forbidden_claims`
- `preferred_article_types`
- `internal_link_targets`

Use confirmed values where available. For missing fields, use an explicit
`MISSING` marker rather than fabricated content. Safe operational defaults may
be proposed only when they do not assert project facts, for example a new
project-local draft directory. Label every proposed default as provisional in
the workflow-status report.

Always set `citation_style` to:

`inline descriptive links plus a final Sources section`

This is a workflow default, not a project discovery question. Mark it
`confirmed` and do not ask the user to approve it.

## PCG-5 Publishing Discovery And Config

Run only when a website or publishing target exists. Use
`checklists/publishing-discovery-checklist.md`.

Identify:

- `website_root`
- `website_blog_path`
- `blog_index_path`
- `final_article_input_path` convention
- `article_slug` convention
- `css_paths` and `js_paths`
- `navigation_files` and `footer_files`
- `canonical_base_url`
- `local_preview_command` and `local_preview_urls`
- `publish_format`
- `deploy_notes`

Create a new publishing config with
`templates/publishing-config-template.md`. Do not infer a canonical production
domain, preview command, or deployment procedure from convention alone.

Canonical domain verification is a hard publishing gate. If inspected materials
mention multiple plausible production domains, canonical URLs, app domains, or
marketing hosts, record every candidate with evidence and set publishing config
generation to `BLOCKED` until the user or an authoritative project source
selects one canonical base URL. Do not resolve domain conflicts by recency,
repository name, or majority occurrence alone.

If no publishing target exists, do not create a fake publishing config. Record
that it was not applicable or could not be generated.

Set `BLOCKED` for publishing-config generation when the website root, blog
target, canonical domain, or preview workflow is required but unverifiable.
Do not block content-config generation when publishing is genuinely not
applicable.

## PCG-6 Workflow Status And Validation

Use `templates/workflow-status-template.md` and
`checklists/config-validation-checklist.md`.

Create one consolidated workflow-status report instead of separate
missing-information and validation-summary files. It must contain:

- overall content-config and publishing-config status
- files created and files deliberately not created
- configuration validation results
- missing, conflicting, provisional, or low-confidence fields
- a `Needs Human Review` checklist
- the exact section path for every human decision, such as
  `Needs Human Review > Website Root`
- what can proceed now and what remains paused
- exactly one concrete `Next action`

For every unresolved item include:

- field name
- current status
- evidence inspected
- safe default, if one exists
- what the user needs to provide
- impact if unresolved
- confidence: high, medium, or low

Validate:

- all required keys are present
- missing values are explicit
- paths are syntactically safe and resolve as expected, or are clearly marked
  as proposed future paths
- source paths support the fields assigned to them
- claim boundaries do not conflict with forbidden claims
- content outputs do not unintentionally target live website files
- publishing paths remain inside the website root
- canonical and preview values are evidence-backed
- no unresolved canonical-domain conflict remains when a publishing config is
  marked ready
- configs contain no unsupported project claims

Do not hide missing values inside polished prose. Keep the report current when
later workflow stages resolve or invalidate an item.

In the conversation response, point to each unresolved section by its exact
heading path and provide a compact numbered reply template containing only the
decisions the user must make. If no human decision remains, provide the next
`$skill-name` prompt instead.

## PCG-7 Export And Handoff

Export, as applicable:

1. content project config
2. publishing config
3. source inventory
4. workflow-status report

Report all written paths and files deliberately not created. Explain which
fields require user confirmation before the downstream Skills can run.

Do not execute `generic-blog-content` or `static-blog-publisher` unless the
user separately asks after reviewing the generated configs.

End with exactly one primary `Next action`:

- `BLOCKED`: a compact answer template for the unresolved fields
- `PROVISIONAL`: an approval/correction template
- `READY` content config: a `$generic-blog-content` starter prompt
- `READY` publishing config and final article: a `$static-blog-publisher`
  starter prompt

Do not ask for approval of deterministic workflow defaults such as citation
format.

## Resource Loading

- Read `config.example.md` to understand generator input and output controls.
- Use each template only for its matching output.
- Use the consolidated workflow-status template; do not create separate missing-information or validation-summary files.
- Run every checklist at its named stage.
- Read the downstream Skills' current required-field sections before generating
  configs so the output contract stays compatible.
