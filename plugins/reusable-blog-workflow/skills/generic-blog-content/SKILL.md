---
name: generic-blog-content
description: Create project-agnostic blog directions, briefs, drafts, reviews, audits, and clean final articles from raw input. Use when blog work must follow a supplied project configuration, route among common article types, enforce citation and product-claim gates, stop before publishing, or explain how to use the reusable blog workflow.
---

# Generic Blog Content

Create public-facing blog content without assuming a particular project,
product, market, audience, or website.

## Faithful Workflow Contract

This Skill is the project-agnostic packaging of the original GEO-first Blog
workflow. Preserve its full stage contract even when stages are grouped:

| Original stage | Reusable stage | Required result |
| --- | --- | --- |
| B0 Raw Input Intake | GBC-1 | Separate facts, assumptions, risks, and minimum missing information. |
| B1 Variants And Angles | GBC-2 | Record one to three distinct directions and a ranked first choice. |
| B2 Audience / Purpose / Type | GBC-3 | Make reader, content job, type, and companion variants explicit. |
| B2.5 Product Match And Claim Verification | GBC-3 before outline | Decide product mention and allowed, caveated, unresolved, and forbidden claims before drafting. |
| B3 GEO Outline / Length / Citation Plan | GBC-3 | Plan opening answer, extraction, length, sources, visuals, FAQ, and CTA. |
| B4 Format-Specific Draft | GBC-4 | Follow the selected variant and use only cleared claims. |
| B5 Eight-Layer Review | GBC-5 and GBC-6 | Run GEO, SEO, audience/format/length, readability, source/citation, claim, visual, and editorial checks. |
| B6 Final Article And Audit | GBC-7 | Produce a clean final article and paired workflow audit. |
| B7 Website Preview | `static-blog-publisher` | Keep website work separate and explicitly authorized. |

Read `references/full-workflow-contract.md` for normative stage rules and
`references/prompt-library.md` for stage prompts, fast paths, strategy records,
audits, and website-preview handoff. These references are part of the Skill
contract.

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

## Required project configuration

Read the project config before any ideation, research, drafting, review, or
export. Resolve configured paths relative to the config file unless the config
states another base.

The config must define:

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

Lists may be empty only when that is meaningful and explicit. A path may point
to a file, directory, or documented source collection. Do not silently replace
missing fields with general knowledge.

## Global boundaries

- Do not assume project-specific facts, terminology, positioning, features,
  outcomes, constraints, or claims.
- Treat configured product sources as the authority for current product facts.
- Treat claim boundary sources and `forbidden_claims` as hard constraints.
- Treat research notes as leads or context, not proof that a behavior,
  condition, preference, or market pattern is prevalent.
- Treat internal product files, local paths, private repositories, and source
  inventories as evidence for the paired audit, not as public citations. Public
  product citations should use official website pages or other user-approved
  public product pages. If no public page supports the exact product claim,
  rewrite the public claim more broadly, use a clearly labeled broad official
  homepage citation, or mark the claim unresolved instead of citing internal
  implementation files.
- Do not make unsupported product claims.
- If a factual claim needs a citation and no verified source exists, narrow,
  rewrite, label, or remove it.
- If the relevant product source is missing, mark the product claim unresolved.
- Do not let unresolved claims enter the final article.
- Do not expose local filesystem paths, private repository paths, or internal source inventory paths in the public article's `Sources` section; keep those references in the paired audit.
- Write briefs only to `brief_output_path`, drafts only to
  `draft_output_path`, clean final articles only to `final_output_path`, and
  conditional audit details only to `audit_output_path`.
- A project may point all four output paths to one article-run folder. Use
  filename prefixes `brief-`, `draft-`, `audit-`, and `final-` followed by the
  same article slug.
- Read `published_log_path` for duplication and internal-link context when it
  exists. Do not treat it as proof of facts and do not update it in this Skill.
- Do not overwrite an existing output without explicit approval.
- Do not edit website files, update a live blog, push, deploy, or publish
  automatically.

## Missing Information Gate

Run this gate before every GBC stage:

- `READY`: Required configuration, intent, sources, and decisions are confirmed.
- `PROVISIONAL`: A safe editorial default exists, is reversible, and does not
  create a factual or product assumption. Explain it and wait for approval.
- `BLOCKED`: Required configuration, reader intent, product evidence, claim
  boundary, citation evidence, output path, or approval is missing or
  conflicting. Stop before the affected output.

When paused, report the missing field or decision, why it is needed, what the
user must provide, safe default or `none`, impact, confidence, changes already
made, and resume stage. Ask only questions required for the next safe action.

After the user responds, validate the information and resume from the paused
GBC stage. Do not repeat completed discovery or review work unless the new
information invalidates it.

Every status, review, or export response must end with a concrete `Next action`.
Give an exact reply template, next `$skill-name` prompt, or manual review task.
Never end with status alone.

Use this citation format automatically:

`inline descriptive public links plus a final Sources section; internal/local source paths belong in the paired audit, not in the public article`

Do not request approval for citation format. A project config may repeat this
value for clarity, but its absence is not blocking or provisional.

## GBC-0 Project Config Check

1. Locate and read the project config.
2. Confirm all required fields exist and have usable values.
3. Validate that configured source and output paths are understandable and do
   not conflict.
4. Read the minimum relevant product, research, claim-boundary, published-log,
   and internal-link sources needed for the request.
5. Record missing, inaccessible, empty, or contradictory sources.

If the config is missing, ask for the minimum required fields listed above.
Do not generate directions or infer project-specific answers while waiting.

If a nonessential source is unavailable, continue only when the affected
content can be omitted safely. If product truth or claim boundaries cannot be
established, block product claims and clearly report the limitation.

Set `BLOCKED` when the project config, target audience, positioning, product
sources needed by the topic, claim boundaries, or output paths are missing.

## GBC-1 Raw Input Intake

Accept incomplete input. The user may provide any combination of:

- raw topic
- content goal
- pain point
- product feature
- reference links
- research insight
- target reader
- must mention
- must avoid

Normalize the input into the `Raw Input` section of
`templates/article-brief-template.md`. Do not create a separate input file
unless the user or project configuration explicitly requires one. Separate:

- user intent and constraints
- supplied facts and their sources
- interpretations, hypotheses, and opinions
- product statements requiring verification
- open questions that materially change the direction

Preserve uncertainty. Do not upgrade a raw observation or research note into a
general claim.

Set `BLOCKED` when the content goal or target reader is too unclear to choose a
responsible direction. Minor format or length choices may be `PROVISIONAL` when
a safe default exists.

## GBC-2 Auto Brief & Angle Generation

Create the article brief at `brief_output_path`. Generate one to three
genuinely distinct article directions. Prefer the
configured `preferred_article_types`, but choose another supported type when it
better serves the reader and explain why.

For every direction include:

- article type
- title idea
- target reader
- pain point / reader problem
- product or project connection
- search intent
- GEO answer target
- source needs
- visual needs
- CTA
- confidence
- assumptions
- missing information

Confidence describes confidence in the direction's fit, not certainty that its
claims are true. Identify which assumptions require product confirmation or
external evidence.

Ask the user to choose a direction when selection is material and has not been
delegated. Otherwise select the strongest direction and state the reason.

Direction selection is `BLOCKED` when materially different options would
change claims, audience, or product positioning and the user has not delegated
the choice.

## GBC-3 Article Type Routing

Select one primary type. Secondary patterns may support it without obscuring
the article's central reader job.

Before outlining, run Product Match and Claim Verification. Record the reader
problem, proposed fit, match status, mention decision, claims allowed, claims
allowed with caveat, unresolved claims, forbidden claims, safe wording,
product-section guidance, CTA guidance, and audit requirement. Unresolved
claims must not enter the outline or draft. Required caveats must appear in
public wording, not only in internal review.

### 1. Pain Point Article

- **Best use case:** The reader wants to understand or address a recurring
  problem.
- **Structure:** Recognizable problem, stakes, causes or contributing factors,
  practical response, limits, optional project connection, CTA.
- **Evidence needs:** Evidence for prevalence, causes, consequences, and
  recommended interventions; product evidence for any product connection.
- **Visual needs:** Process diagram, decision aid, checklist, or contextual
  product screenshot when it makes a step clearer.
- **Risks:** Exaggerating prevalence, diagnosing readers, fear-based framing,
  or presenting the product as a guaranteed solution.
- **A/B variants:** Generate when problem-first versus outcome-first openings,
  broad versus narrow reader framing, or educational versus product-adjacent
  treatment could materially change usefulness.

### 2. Product Education Article

- **Best use case:** The reader needs to understand a verified capability,
  workflow, limitation, setup choice, or product behavior.
- **Structure:** Reader goal, capability explanation, prerequisites, steps,
  examples, limits, optional FAQ when it adds distinct reader value, CTA.
- **Evidence needs:** Current product sources for every feature, state,
  workflow, availability, limitation, price, or outcome claim.
- **Visual needs:** Screenshot placeholders for UI steps, annotated flows, or
  before/after states when supported by the product.
- **Risks:** Inventing behavior, documenting stale UI, hiding limitations, or
  turning roadmap language into a current feature.
- **A/B variants:** Generate when novice versus advanced readers require
  different depth, or task-first versus feature-first framing changes clarity.

### 3. Concept Article

- **Best use case:** The reader needs a definition, model, distinction, or
  explanation before taking action.
- **Structure:** Direct definition, why it matters, components or mechanism,
  examples and non-examples, misconceptions, applications, CTA.
- **Evidence needs:** Authoritative definitions, primary research where
  relevant, and citations for non-obvious mechanisms or effects.
- **Visual needs:** Concept map, taxonomy, comparison table, or explanatory
  diagram.
- **Risks:** Treating a contested concept as settled, oversimplifying evidence,
  or forcing an unnecessary product connection.
- **A/B variants:** Generate when a definition-led versus scenario-led opening,
  or beginner versus expert explanation, should be tested.

### 4. Use Case Article

- **Best use case:** The reader wants to apply a product, method, or practice in
  a specific context.
- **Structure:** Scenario, reader goal, prerequisites, step-by-step use,
  expected result, constraints, alternatives, CTA.
- **Evidence needs:** Product sources for capabilities and boundaries; research
  for contextual claims and expected outcomes.
- **Visual needs:** Workflow diagram, scenario table, checklist, or product
  screenshots at decision points.
- **Risks:** Presenting an illustrative scenario as a typical result, skipping
  prerequisites, or promising outcomes beyond evidence.
- **A/B variants:** Generate when role-specific, context-specific, or
  simple-versus-advanced workflows need distinct versions.

### 5. Comparison Article

- **Best use case:** The reader is choosing between products, methods,
  categories, or approaches.
- **Structure:** Decision context, declared criteria, like-for-like comparison,
  tradeoffs, best-fit guidance, limitations, CTA.
- **Evidence needs:** Current and comparable sources for every option, explicit
  criteria, and support for all relative, superiority, pricing, and capability
  claims.
- **Visual needs:** Comparison table, decision tree, criteria matrix, or
  screenshots showing comparable workflows.
- **Risks:** Cherry-picking, stale competitor facts, false equivalence,
  undisclosed criteria, or unsupported "best" claims.
- **A/B variants:** Generate when different reader priorities legitimately
  produce different recommendations or when neutral versus project-led framing
  needs review.

Record the selected type, routing rationale, meaningful alternatives
rejected, target length, and FAQ decision in
`templates/article-brief-template.md`. The brief is the authority for article
direction and length. Project configuration may provide defaults, but the brief
sets the per-article decision.

## GBC-4 Draft Generation

Create the public-facing draft and write it to `draft_output_path`.

- Align vocabulary, rhythm, formality, and persuasion level with
  `brand_voice`.
- Serve `target_audience` and remain consistent with `positioning_summary`.
- Use one H1 followed by meaningful H2 and H3 headings.
- Use no paragraph indentation for web articles.
- Answer the central question early.
- Use search language naturally; do not write to keyword quotas.
- Make definitions, steps, criteria, and key answers understandable when
  extracted by search or generative systems.
- Use only verified product facts and permitted claims.
- Apply inline descriptive public links and include a final `Sources` section only for public sources, such as public URLs, DOI links, official docs, or other reader-accessible references.
- Record local project files and private source paths in the paired audit instead of the public `Sources` section.
- For every external source used to support a factual claim, record a source
  reliability card in the audit before drafting or final export. The card must
  name the source type, author or organization, date or freshness, primary or
  derived status, what exact claim it supports, support fit
  (`exact`/`partial`/`none`), limitations, and publish decision.
- Use only relevant configured `internal_link_targets`.
- Include `[SCREENSHOT PLACEHOLDER: description and purpose]` where product UI
  is needed and no approved image is available.
- Keep draft-only citation and claim markers explicit.

Use `templates/draft-template.md`; do not mistake its placeholders for project
facts.

## GBC-5 Multi-layer Review

Run all eight layers in `checklists/seo-geo-checklist.md` and revise before
export:

1. GEO review
2. SEO review
3. audience / format / length review
4. readability review
5. source quality and citation readiness
6. claim boundary review
7. visual decision and image QA
8. editorial self-check

Also use `checklists/citation-readiness-checklist.md`,
`checklists/product-claim-gate-checklist.md`, and
`checklists/editorial-self-check.md` for the detailed gates.

For each editorial item record `pass`, `light edit needed`, or
`major edit needed`. Apply one automatic public-article revision when every
finding is light. If any finding is major, stop and report it before a broad
rewrite. Apply actionable wording fixes and required caveats to the article
instead of leaving them only in the audit.

No blocking citation or product-claim issue may pass to GBC-7.

Missing verified evidence for a required factual claim is `BLOCKED` until the
claim is supported, rewritten, or removed. Missing product sources leave
product claims unresolved and block final export.

## GBC-6 Compact Internal Review

Use `templates/compact-internal-review-template.md`.

Keep the default review short:

- blocking issues
- important improvements
- status of each GBC-5 layer
- revisions made
- export decision

Do not embed detailed claim cards in the article or compact review. Create a
paired workflow audit at `audit_output_path` for every complete article run.
Keep it compact for low-risk work and detailed when any of these apply:

- multiple disputed or high-risk claims
- regulated, safety-sensitive, financial, medical, or legal implications
- comparison or superiority claims
- conflicting sources
- unresolved product-source gaps
- a user request for a traceable claim audit

Each detailed claim card should contain the claim, location, source, support
status, boundary or risk, and resolution. Use
`templates/article-audit-template.md`. A compact audit still records direction,
Product Match, review statuses, revisions, and remaining manual tasks.

## GBC-7 Publish Export

Export the clean final article to `final_output_path` only after all blocking
reviews pass. Use `templates/final-article-template.md` and
`checklists/publish-export-checklist.md`.

Include, as configured or applicable:

- frontmatter
- article body
- FAQ according to the configured publication contract; the faithful default
  requires an FAQ section
- CTA from `default_cta` or an explicitly approved alternative
- Sources section when public sources are used; never include local filesystem paths or private repository paths in public copy
- No external source may remain in the public article unless its audit source
  reliability card concludes that it supports the exact nearby claim or the
  claim has been narrowed to match the source.
- screenshot placeholders that still require production assets

Exclude:

- internal review notes
- audit details
- claim cards
- workflow notes
- drafting commentary
- unresolved citation or claim markers
- unsupported claims

Report the brief, draft, final, and any conditional audit paths. State clearly that the output is
local and has not been published. Do not update `published_log_path`; that
belongs to a separate, explicitly authorized publishing workflow.

GBC-7 requires `READY`. Do not export a final article under `PROVISIONAL` or
`BLOCKED` status.

## Resource loading

- Read `references/full-workflow-contract.md` for every end-to-end article run.
- Read `references/prompt-library.md` for named stages, fast paths, audits,
  topic-map or angle-bank work, and usage prompts.
- Use the `Raw Input` section of `templates/article-brief-template.md` for GBC-1.
- Use `templates/article-brief-template.md` for GBC-1, GBC-2, and GBC-3.
- Use `checklists/article-type-router.md` as supplemental routing guidance.
- Use `templates/draft-template.md` for GBC-4.
- Use the SEO/GEO, citation, claim, and editorial checklists for GBC-5.
- Use `templates/compact-internal-review-template.md` for GBC-6.
- Use `templates/article-audit-template.md` for the paired audit.
- Use `templates/topic-map-entry-template.md` and
  `templates/angle-bank-entry-template.md` for reusable strategy records.
- Use `templates/final-article-template.md` and
  `checklists/publish-export-checklist.md` for GBC-7.
- Run `scripts/check_article_package.py` after creating a complete local
  article package.
