# Blog GEO Workflow Documentation

This page is the human-readable map of the complete reusable Blog workflow.
The commands in `README.md` start the workflow; they are not the full rules.

## Primary Complete Contract

The single best document for the complete content process is:

[`plugins/reusable-blog-workflow/skills/generic-blog-content/references/full-workflow-contract.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/references/full-workflow-contract.md)

It defines the faithful B0-B7 workflow:

- B0 raw-input intake
- B1 article variants and angles
- B2 audience, purpose, and article-type routing
- B2.5 Product Match and claim verification
- B3 GEO-first outline, length, and citation planning
- B4 format-specific drafting
- B5 eight-layer review
- B6 clean final article and paired audit
- B7 separate website-preview handoff

## Complete Documentation Map

### End-To-End Operation

- [`generic-blog-content/SKILL.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/SKILL.md):
  executable content rules, gates, stage behavior, required configuration, and
  resource-loading instructions.
- [`full-workflow-contract.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/references/full-workflow-contract.md):
  concise normative B0-B7 contract.
- [`prompt-library.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/references/prompt-library.md):
  Prompt 00-12 for the full run, individual stages, draft review, citation
  audit, product-claim audit, topic map, angle bank, and website handoff.
- [`blog-workflow-runner/SKILL.md`](plugins/reusable-blog-workflow/skills/blog-workflow-runner/SKILL.md):
  one-command orchestration, stage order, failure handling, and publishing
  authorization.

### Project Onboarding

- [`project-config-generator/SKILL.md`](plugins/reusable-blog-workflow/skills/project-config-generator/SKILL.md):
  PCG-0 through PCG-7 project discovery, source inventory, claim-boundary
  discovery, content configuration, publishing configuration, validation, and
  handoff.
- [`project-config-generator/USAGE.md`](plugins/reusable-blog-workflow/skills/project-config-generator/USAGE.md):
  human-facing inputs, prompts, examples, outputs, and limitations.

### Article Rules And Review

- [`article-type-router.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/checklists/article-type-router.md):
  Pain Point, Product Education, Concept, Use Case, and Comparison routing.
- [`seo-geo-checklist.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/checklists/seo-geo-checklist.md):
  all eight review layers.
- [`citation-readiness-checklist.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/checklists/citation-readiness-checklist.md):
  exact claim-source support requirements.
- [`product-claim-gate-checklist.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/checklists/product-claim-gate-checklist.md):
  blocking product-claim checks and resolution options.
- [`editorial-self-check.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/checklists/editorial-self-check.md):
  readability, structure, voice, and integrity review.
- [`publish-export-checklist.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/checklists/publish-export-checklist.md):
  final export requirements.

### Final Files And Traceability

- [`article-brief-template.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/templates/article-brief-template.md):
  B0-B3 decisions and the drafting gate.
- [`article-audit-template.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/templates/article-audit-template.md):
  Product Match, source review, all eight review results, revisions, and
  remaining manual tasks.
- [`final-article-template.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/templates/final-article-template.md):
  clean public article contract.
- [`topic-map-entry-template.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/templates/topic-map-entry-template.md)
  and
  [`angle-bank-entry-template.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/templates/angle-bank-entry-template.md):
  reusable topic and angle records.

### Static Website Publishing

- [`static-blog-publisher/SKILL.md`](plugins/reusable-blog-workflow/skills/static-blog-publisher/SKILL.md):
  SBP-0 through SBP-7 configuration checks, article validation, HTML
  conversion, page creation, index and navigation updates, SEO metadata, and
  local preview.
- Publishing checklists live under
  [`static-blog-publisher/checklists/`](plugins/reusable-blog-workflow/skills/static-blog-publisher/checklists/).

## Stage Order And Outputs

### 1. Configure The Project

Run `project-config-generator`. It creates or validates the project config,
source inventory, workflow status, and optional publishing config. Missing or
conflicting product truth and claim boundaries block affected work.

### 2. Create The Article

Run `generic-blog-content`. It executes B0-B6, writes a brief and draft,
verifies Product Match before outlining, runs all eight reviews, applies one
light revision pass, and creates a clean final article plus paired audit.

### 3. Validate The Package

Use `scripts/check_article_package.py` to catch missing frontmatter, FAQ, CTA,
paired audits, unresolved markers, claim cards, and internal workflow content
inside the public article.

### 4. Create Local Website Files

Run `static-blog-publisher` only with explicit authorization. It converts the
final article into configured local static HTML and verifies the preview. It
does not push, deploy, or publish remotely.

## Short And Full Usage Guides

- [`GETTING_STARTED.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/GETTING_STARTED.md):
  human-facing three-stage guide and example prompts.
- [`QUICK_START.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/QUICK_START.md):
  shortest prompts only.
- [`USAGE.md`](plugins/reusable-blog-workflow/skills/generic-blog-content/USAGE.md):
  detailed content-Skill inputs, configuration, outputs, checks, and
  limitations.

The full contract and checklists govern behavior. Quick-start prompts only
select an entry point.
