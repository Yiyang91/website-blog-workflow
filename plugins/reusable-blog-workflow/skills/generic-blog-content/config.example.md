# Generic Blog Content Configuration

Copy this file to a project-owned path and replace placeholders. The required
fields match the contract in `SKILL.md`.

## Required Project Fields

- `project_name`: Project or product name
- `project_type`: Product, service, publication, organization, or other type
- `target_audience`: Primary intended readers
- `brand_voice`: Tone, vocabulary, formality, and persuasion guidance
- `positioning_summary`: Approved description of the project's role and value

## Required Source And Claim Fields

- `product_source_paths`: Authoritative product files or directories
- `research_source_paths`: Approved research files or directories; may be `[]`
- `claim_boundary_paths`: Approved, restricted, or sensitive claim guidance
- `forbidden_claims`: Explicitly prohibited claims; may be `[]`

Citation format is fixed by the Skill:
`inline descriptive public links plus a final Sources section; internal/local source paths belong in the paired audit, not in the public article`.

## Required Output Fields

- `brief_output_path`: Approved article brief file or directory
- `draft_output_path`: Working draft file or directory
- `final_output_path`: Clean final article file or directory
- `audit_output_path`: Detailed claim audit destination when needed
- `published_log_path`: Existing published-topic log or a planned safe path

Content output paths must not point into a live website tree. They may all
point to one self-contained article-run folder. Use stage-prefixed filenames:
`brief-[slug].md`, `draft-[slug].md`, `audit-[slug].md`, and
`final-[slug].md`.

## Required Editorial Fields

- `default_cta`: Default CTA or `none`
- `preferred_article_types`: Any of the five supported article types
- `internal_link_targets`: Approved internal destinations; may be `[]`

## Optional Enhancements

- `primary_locale`: Language and regional convention
- `preferred_terminology`: Approved terms or source path
- `prohibited_terminology`: Terms to avoid; may be `[]`
- `default_word_count_range`: Suggested range
- `frontmatter_schema`: Required publication fields and formatting
- `slug_rules`: Slug conventions
- `external_research_allowed`: `yes` or `no`
- `allowed_source_types`: Permitted external source types
- `source_recency_rules`: Freshness requirements
- `external_source_card_required`: Recommended `yes`; external sources used in
  public copy must be reviewed for reliability and exact claim support in the
  paired audit
- `seo_topic_or_keyword_source`: Path or `provided per request`
- `geo_answer_style`: Preferred extractable-answer style
- `direction_selection_required`: `yes` or `no`
- `overwrite_policy`: Recommended `never without approval`
- `additional_review_requirements`: Additional project checks; may be `[]`
- `citation_style`: Optional compatibility field; when present, use the fixed
  workflow value
