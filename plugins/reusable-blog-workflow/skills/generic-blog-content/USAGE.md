# Generic Blog Content Usage

## What This Skill Does

`generic-blog-content` turns incomplete raw input into a reviewed, clean final
blog article. It:

1. validates a project configuration
2. accepts raw topics, goals, reader problems, product features, links, and
   constraints
3. proposes one to three article directions
4. routes the selected direction to an article type
5. writes a public-facing draft
6. reviews SEO, GEO, readability, citations, product claims, and editorial
   quality
7. exports a clean final article

It supports Pain Point, Product Education, Concept, Use Case, and Comparison
articles. It is project-agnostic: project facts, voice, claims, paths, and
sources come from configuration, not from the Skill.

## Inputs

Provide:

- the path to a completed project config
- raw input, either inline or in a file
- any known deadline, locale, length, format, or approval constraint
- a direction choice, or permission for Codex to choose the strongest direction

Raw input may be incomplete. Useful inputs include:

- topic or working idea
- content goal
- target reader or pain point
- product feature
- reference links or research notes
- facts or terms that must appear
- claims, topics, or wording to avoid

Research notes are treated as leads, not automatic proof.

## What A Project Config Is

A project config is a project-owned Markdown file that tells the Skill what is
true for one project. It separates reusable workflow instructions from:

- product facts and claim boundaries
- audience and positioning
- brand voice
- research sources and citation style
- output locations
- article preferences, CTA, and internal links

The Skill must read this file before doing content work. Missing facts are not
filled from assumptions.

## Create A Config For A New Project

1. Create a project-owned config file outside the reusable Skill directory.
   A common location is `content/blog-content-config.md`.
2. Start from `config.example.md` or
   `templates/project-config-template.md`.
3. Replace placeholders with project-specific values.
4. Point source fields to maintained files or directories.
5. Make output paths distinct from live website files.
6. Use explicit empty lists such as `[]` when a list is intentionally empty.
7. Review forbidden claims and claim boundaries with the project owner.
8. Give Codex the config path whenever invoking the Skill.

Example for a fictional new project:

```markdown
# Blog Content Config

- project_name: Northstar Notes
- project_type: B2B writing application
- target_audience: Small editorial teams
- brand_voice: Clear, practical, calm, and non-hyped
- positioning_summary: A workspace for planning and reviewing long-form content
- product_source_paths:
  - docs/product/
- research_source_paths:
  - research/editorial-workflows/
- claim_boundary_paths:
  - docs/claims/approved.md
  - docs/claims/restricted.md
- brief_output_path: content/runs/article-slug/
- draft_output_path: content/runs/article-slug/
- final_output_path: content/runs/article-slug/
- audit_output_path: content/runs/article-slug/
- published_log_path: content/published-log.md
- default_cta: Explore the documented workflow
- forbidden_claims:
  - guarantees higher search rankings
  - replaces professional editors
- preferred_article_types:
  - Pain Point Article
  - Product Education Article
  - Use Case Article
- citation_style: Markdown links with a Sources section
- internal_link_targets:
  - /features/
  - /guides/
```

Paths above are examples, not required directory names.

## Required And Optional Fields

The minimum required fields are defined by `SKILL.md`:

| Field | Purpose |
| --- | --- |
| `project_name` | Identifies the project. |
| `project_type` | Describes the product, service, publication, or organization. |
| `target_audience` | Defines the intended reader. |
| `brand_voice` | Controls tone, vocabulary, and persuasion style. |
| `positioning_summary` | Defines the project's approved role and framing. |
| `product_source_paths` | Points to authoritative product facts. |
| `research_source_paths` | Points to approved research material. |
| `claim_boundary_paths` | Points to approved, restricted, or sensitive claim rules. |
| `brief_output_path` | Destination for the brief that preserves raw input and article decisions. |
| `draft_output_path` | Destination for working drafts. |
| `final_output_path` | Destination for clean final articles. |
| `audit_output_path` | Destination for detailed claim audits when needed. |
| `published_log_path` | Used to detect duplication and published-topic context. |
| `default_cta` | Supplies the normal article CTA; may be `none`. |
| `forbidden_claims` | Lists claims the article must not make. |
| `preferred_article_types` | Prioritizes supported article types. |
| `internal_link_targets` | Lists approved internal link destinations. |

All minimum fields must be present. List fields may be explicitly empty. A CTA
may be `none`. If an audit is never normally needed, `audit_output_path` still
needs a safe destination for exceptional cases.

Additional fields in `config.example.md` are optional enhancements unless the
project adopts them as required. Examples include locale, word-count range,
frontmatter schema, slug rules, terminology lists, source-recency rules, and
approval behavior.

Citation style is not an approval item. The Skill always uses inline
descriptive links plus a final Sources section.

## Prompt Codex To Use The Skill

Reference the Skill and config path explicitly. The most reliable trigger is:

```text
$generic-blog-content
Use project config [path] and the raw input below.
```

Codex may also select this Skill automatically when a request matches the
Skill description, such as generating a reviewed blog article from raw input.
Use explicit invocation when claim controls and output paths matter.

## When Information Is Missing

The Skill reports `READY`, `PROVISIONAL`, or `BLOCKED`.

- `BLOCKED` pauses when required config, audience, content goal, product source,
  claim boundary, evidence, output path, or material direction choice is
  missing.
- `PROVISIONAL` proposes only a safe editorial default and waits for your
  approval.
- Final export requires `READY`; unresolved claims or citations cannot pass.
- After you answer, the Skill resumes from the paused stage instead of
  restarting completed work.
- Every result includes an exact `Next action`; status alone is not considered
  a complete handoff.

## Example: Running From Raw Input

```text
$generic-blog-content

Project config:
content/blog-content-config.md

Raw input:
Our customers often begin with scattered review notes. Write an article about
turning those notes into a clear editorial decision.

Must mention:
- the approved review workflow

Must avoid:
- productivity guarantees

Generate 1-3 directions, choose the strongest if the evidence supports it,
create the draft, run every review gate, and export the clean final article.
Do not publish or edit website files.
```

To stop after directions:

```text
Use the generic-blog-content Skill with config
content/blog-content-config.md. Generate three article directions from the raw
input below, but do not draft until I select one.

[raw input]
```

## Example: Feelune

Feelune may use the same generic workflow by keeping all Feelune-specific facts
in a project-owned config and source files:

```text
Use the generic-blog-content Skill.
Read the Feelune project config at ops/blog/feelune-content-config.md.

Raw input:
[topic, reader problem, links, and constraints]

Generate up to three directions, run all claim and citation gates, and export
only a clean final article. Do not modify the website or publish anything.
```

The reusable Skill must not encode Feelune's product concepts or claims. The
example path is illustrative and must match the real project config if used.

## Expected Output Files

Exact names come from configuration. Typical outputs are:

- brief at `brief_output_path`, containing the normalized raw input, selected direction, target length, and FAQ decision
- draft at `draft_output_path`
- clean final article at `final_output_path`
- detailed claim audit at `audit_output_path`, only when needed

The compact internal review is reported in the conversation by default rather
than saved as another file. A separate raw-input file is not created unless the
user or project explicitly requires one.

The final article may contain configured frontmatter, article body, CTA,
Sources, and unresolved screenshot placeholders. Include FAQ only when the
approved brief says it adds distinct reader value. It must not contain internal
review notes, claim cards, audits, TODOs, or workflow commentary.

The Skill reads `published_log_path` but does not update it.

## Checks Before Publishing

Before handing the final article to a publishing workflow, verify:

- the title, description, date, author, and slug metadata are correct
- the article serves the intended audience and selected search intent
- every product statement matches current product sources
- citations support the exact nearby claims
- no forbidden, unresolved, comparative, or guaranteed claim remains
- research notes have not been presented as proof of prevalence
- FAQ, CTA, Sources, and internal links are appropriate
- screenshot placeholders are intentional and production-ready or clearly
  pending
- no internal review, audit, claim card, prompt, or TODO appears
- the final path is correct and the article has human approval

## What The Skill Never Does Automatically

The Skill must never automatically:

- invent project facts or unsupported product claims
- treat research notes as proof of market prevalence
- approve a claim without a verified source
- overwrite existing output without approval
- edit website files or blog indexes
- update the published log
- commit or push changes
- deploy or publish content

## Current Limitations

- It produces Markdown-oriented article artifacts, not CMS entries or website
  pages.
- It does not create or upload production images and screenshots.
- It cannot approve unsupported product claims or replace missing evidence.
- It does not perform live keyword-volume research unless separately requested
  and authorized with suitable research access.
- It cannot guarantee search ranking, generative-engine citation, traffic, or
  conversion outcomes.
- It does not update the published log or website automatically.
