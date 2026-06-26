# GEO-First Blog Workflow Contract

This is the normative, project-agnostic form of the original Blog workflow.
Project configuration supplies product truth, brand voice, paths, publishing
rules, and claim boundaries. It may tighten this contract but must not silently
remove a stage or gate.

## Allowed Inputs

Accept rough topics, product features, reader pain, research or community
insights, links, draft fragments, CTAs, and must-use or must-avoid constraints.
Proceed with reversible editorial defaults when safe. Ask only for information
whose absence would make the article risky or directionless.

Community evidence may support reader language, pain-point discovery, and
questions worth answering. It must not be treated as search volume, market
prevalence, broad behavior, or product effectiveness. A request for fresh
community research requires successful live browser access; saved evidence
must not be presented as a fresh pass.

## B0 Raw Input Intake

Capture raw input, requested output, reader, pain point, product connection,
sources, CTA, must mention, must avoid, user-supplied facts, assumptions,
minimum missing information, the risk of wrong assumptions, and a safe default.
Keep facts, interpretations, and unresolved claims separate.

## B1 Article Variants And Angles

Generate one to three genuinely different directions. For each record title,
article type, purpose, variant, reader, search intent, GEO answer target,
length, reader problem, honest product connection, evidence, evidence gaps,
citation level 0-3, CTA, risks, assumptions, and companion variants.

Rank the first article by usefulness, claim safety, GEO usefulness, format fit,
and honest product fit. Multiple variants may continue when they serve
meaningfully different jobs.

## B2 Audience, Purpose, And Article Type

Choose Pain Point, Product Education, Concept, Use Case, or Comparison as the
primary type. Record primary and secondary audiences, human reader goal, AI
answer-engine goal, content job, and variant relationship.

## B2.5 Product Match And Claim Verification

Run before outlining and drafting. Compare the reader problem with configured
primary product sources and claim boundaries. Record match status, mention
decision, claims allowed, claims allowed with caveat, unresolved claims,
forbidden claims, safe wording, section guidance, CTA guidance, and audit need.

- Weak fit must not force a product section.
- Unresolved claims must not enter public copy.
- Caveats that change meaning must appear in public copy.
- The gate must shape the outline, body, and CTA.

## B3 GEO-First Outline, Length, And Citation Plan

Plan H1, SEO title, description, opening answer, answer extraction,
definitions, H2/H3 structure, FAQ, source needs, exact claims needing evidence,
verified product claims, claims to avoid, visuals, and CTA placement.

Choose length by content job: short for narrow answers; standard for practical
and product-education work; long for theory, mechanism, comparison, or heavy
source handling; flexible for story-led work.

Citation levels are planning labels, not quotas:

- 0: no external citation expected
- 1: light citation need
- 2: moderate citation need
- 3: high citation need

Claim-source fit is mandatory. A source must support the exact wording or the
wording must be narrowed. Prefer primary research, official institutions,
standards, official documentation, and primary product sources. Never present
a candidate source as verified.

Internal product files, local filesystem paths, private repositories, and
source inventories can support the audit, but they are not public citations.
Public product claims should cite official website pages or other approved
public product pages. If no public product page supports the exact claim,
rewrite the claim more broadly, cite a broad official homepage only when that
page genuinely supports the broad statement, or keep the claim out of public
copy.

## B4 Format-Specific Draft

Start with a useful answer, keep paragraphs short, use plain language, and
follow configured voice. Avoid keyword stuffing and vague marketing. Use only
claims cleared in B2.5 and sources supporting the actual wording.

Use real screenshots for product UI. Generated images may not impersonate real
UI. Clearly label hypothetical stories. If the product decision is `CTA only`
or `omit`, do not add a product section.

## B5 Eight-Layer Review

Run and record:

1. GEO review
2. SEO review
3. audience / format / length review
4. readability review
5. source quality and citation readiness
6. claim boundary review
7. visual decision and image QA
8. editorial self-check

Every source-related claim receives one status: `No citation needed`,
`Internal source needed`, `External citation needed`,
`Verified citation ready`, or `Unverified`.

For claims needing review, record exact claim, source type, actual source,
author or organization, year, link or internal path, quality, what it supports,
exact/partial/no fit, safer wording, placement, and publish decision.
Every external source used in public copy must have a source reliability card
with source type, author or organization, date/freshness, primary or derived
status, exact supported claim, support fit, limitations, and publish decision.

Editorial items use `pass`, `light edit needed`, or `major edit needed`.
Apply one light revision pass automatically. Stop before broad rewriting when
any major issue remains. Reviews are instructions for revision, not passive
notes.

## B6 Final Article And Paired Audit

Every complete run creates a clean final article and paired audit.

Faithful default frontmatter fields are `title`, `description`, `slug`, `date`,
`updated`, `readTime`, and `status`.

The final article contains only frontmatter, body, FAQ, CTA, public Sources when reader-accessible sources are used,
and intentional screenshot placeholders. Local filesystem paths and private project source paths belong in the paired audit, not public copy. The audit contains direction
reasoning, alternatives, audience and intent, Product Match and claim
verification, source review, boundaries and caveats, editorial checks, visual
decisions, revisions, and manual tasks.

## B7 Website Preview Handoff

Website conversion is separate and requires explicit authorization. Hand the
clean final article and publishing config to `static-blog-publisher`. Do not
commit, push, deploy, or publish from this content Skill.

## Fast Paths

- Full article from raw input: run B0-B6.
- Existing draft review: run B2.5 and B5, then rebuild final article and audit.
- Citation audit only: create source-status and claim-source-fit cards.
- Product claim gate only: resolve claims and safe wording.
- Topic map or angle bank: create strategy records without drafting.

## Definition Of Done

- B0-B6 records exist in the brief or audit.
- Product Match happened before drafting.
- All eight reviews ran.
- Light fixes were applied and major issues are not hidden.
- Final frontmatter, FAQ, CTA, and Sources when needed are valid.
- The paired audit exists.
- No internal workflow content or unresolved marker remains in public copy.
- Local structure validation passes.
