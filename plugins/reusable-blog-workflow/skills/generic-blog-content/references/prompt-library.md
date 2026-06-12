# Reusable Blog Prompt Library

These prompts expose every original workflow entry point. Replace bracketed
values. Project configuration remains authoritative.

## Prompt 00: Run Full Blog Workflow

```text
Run the reusable GEO-first Blog workflow from B0 through B6.
Project config: [PATH]
Raw input: [PASTE ANY NOTES, TOPIC, PAIN POINT, FEATURE, OR DRAFT FRAGMENT]

Infer safe defaults, generate and rank 1-3 variants, run Product Match before
outlining, draft only cleared claims, run all eight review layers, apply one
light revision pass, and create a clean final article plus paired audit.
```

## Prompt 01: B0 Intake

```text
Run B0 Raw Input Intake using this project config: [PATH]
Raw input: [INPUT]
Separate supplied facts, assumptions, unresolved claims, minimum missing
information, risk if assumptions are wrong, and the safe default path.
```

## Prompt 02: Variants

```text
Run B1 article variant and angle generation.
Project config: [PATH]
Intake: [B0]
Create 1-3 distinct variants, record the full variant fields, recommend which
to draft first, and save useful companion variants.
```

## Prompt 03: Product Match And Outline

```text
Run B2, B2.5, and B3.
Project config: [PATH]
Selected variant: [VARIANT]
Decide product mention and claim status before creating the GEO-first outline,
length route, exact source plan, visual plan, FAQ, and CTA.
```

## Prompt 04: Draft

```text
Run B4 format-specific drafting.
Project config: [PATH]
Approved outline and source plan: [OUTLINE]
Output public draft copy only. Use cleared claims and required caveats.
```

## Prompt 05: Eight-Layer Review

```text
Run B5 on this draft using all eight review layers.
Project config: [PATH]
Draft: [PATH OR CONTENT]
Apply one light revision pass when appropriate. Stop before broad rewriting if
any major edit is required. Put detailed claim cards in the audit.
```

## Prompt 06: Final Article And Audit

```text
Run B6 packaging.
Project config: [PATH]
Article and review records: [PATHS OR CONTENT]
Create a clean final article and paired audit using the standard templates.
```

## Prompt 07: Review Existing Draft

```text
Review an existing Blog draft through Product Match and all eight review
layers, then separate public copy from internal audit material.
Project config: [PATH]
Draft: [PATH]
```

## Prompt 08: Citation And Claim-Source Audit Only

```text
Run a citation and claim-source audit only.
Project config: [PATH]
Article: [PATH]
For each relevant claim record source status, actual source, exact/partial/no
fit, safer wording, and cite/rewrite/remove/leave-uncited decision.
```

## Prompt 09: Product Claim Gate Only

```text
Run the configured Product Claim Gate only.
Project config: [PATH]
Claims: [CLAIMS]
Return source status, exact support, safe wording, forbidden wording, and final
decision for every claim.
```

## Prompt 10: Topic Map Entry

```text
Create a Blog Topic Map entry using the reusable template.
Project config: [PATH]
Topic or variant: [INPUT]
Do not draft the article.
```

## Prompt 11: Angle Bank Entry

```text
Create a Blog Angle Bank entry using the reusable template.
Project config: [PATH]
Idea: [INPUT]
Do not draft the article.
```

## Prompt 12: Website Preview Handoff

```text
Run the static Blog website preview workflow.
Publishing config: [PATH]
Final article: [PATH]
Use static-blog-publisher. Modify only configured local website files and do
not push, deploy, or publish remotely.
```
