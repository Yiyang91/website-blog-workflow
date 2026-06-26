---
name: static-blog-publisher
description: Convert a clean final article into project-configured static HTML, create its blog page, update the blog index and optional navigation, add SEO metadata, and provide local preview instructions without adding dependencies, pushing, deploying, or publishing automatically. Use also when the user asks how to use or complete the reusable blog workflow.
---

# Static Blog Publisher

Convert an approved, public-facing final article into static website files
without assuming a particular project, framework, layout, or deployment system.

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

## Required publishing configuration

Read the publishing config before inspecting or changing website files. Resolve
relative paths from the config file unless the config explicitly defines
another base.

The config must define:

- `project_name`
- `website_root`
- `website_blog_path`
- `blog_index_path`
- `final_article_input_path`
- `article_slug`
- `css_paths`
- `js_paths`
- `navigation_files`
- `footer_files`
- `canonical_base_url`
- `local_preview_command`
- `local_preview_urls`
- `publish_format`
- `deploy_notes`

Lists may be empty only when explicit and meaningful. `navigation_files` may be
empty when no navigation update is requested. `footer_files` may be empty when
the website has no shared footer source. Do not silently guess missing paths,
URLs, commands, markup conventions, or deployment behavior.

## Global boundaries

- Treat the configured website and its existing files as the source of truth
  for markup, CSS classes, scripts, navigation, footer, and URL conventions.
- Change only files required by the configured article page, blog index, and an
  explicitly requested navigation update.
- Preserve unrelated markup, index entries, anchor links, scripts, styles,
  metadata, navigation, and footer content.
- Do not alter the article's substantive claims while converting its format.
- Do not include internal notes, reviews, audits, claim cards, manual tasks, or
  workflow commentary in website pages.
- Do not introduce a build process unless explicitly requested.
- Do not add dependencies unless explicitly requested.
- Do not overwrite an existing article page without explicit approval.
- Do not commit, push to GitHub, deploy, or publish automatically.
- Do not start a persistent local server unless the user explicitly asks.

## Missing Information Gate

Run this gate before every SBP stage:

- `READY`: Required config, paths, public article content, and site conventions
  are confirmed.
- `PROVISIONAL`: A safe, reversible formatting choice exists and the user
  explicitly accepts it.
- `BLOCKED`: A required path, article field, approval, canonical value, site
  convention, or overwrite decision is missing, conflicting, or unsafe. Stop
  before changing website files.

When paused, report the missing field or decision, why it is needed, what the
user must provide, safe default or `none`, impact, confidence, changes made,
and resume stage. Ask the minimum necessary questions.

After the user supplies information, validate it and resume from the paused SBP
stage. Do not recreate already validated files unless the new information
changes them.

Every status, validation, or preview response must end with a concrete
`Next action`. Give an exact reply template, local preview command, or manual
review task. Never end with status alone.

## SBP-0 Publishing Config Check

1. Locate and read the publishing config.
2. Confirm every required field exists and has a usable value.
3. Confirm `website_root` exists and is a directory.
4. Confirm `website_blog_path` resolves inside `website_root`; create only the
   final slug directory when the parent blog path already exists or creation is
   explicitly allowed.
5. Confirm `blog_index_path`, configured CSS and JavaScript paths, navigation
   files, and footer files resolve as documented.
6. Confirm `final_article_input_path` exists and is a readable file.
7. Validate `article_slug` as a safe path segment with no traversal.
8. Derive the destination exactly as:
   `website_blog_path/[article_slug]/index.html`.
9. Confirm the destination, index, navigation, and footer paths remain inside
   `website_root`.
10. Check whether the destination or index already contains the slug, URL, or
    article and follow the overwrite policy.

Stop when a required field or path is missing, ambiguous, inaccessible, or
outside the website root. Ask for the missing config value. Do not infer paths
from repository names or nearby directories.

These conditions are `BLOCKED`. Also block when overwrite approval is required
or the canonical base URL cannot be verified.

## SBP-1 Final Article Validation

Read the complete final article before conversion. Confirm it contains only
public-facing material and publication metadata.

Reject the article and return it to the content workflow when it contains
unresolved claims, citation markers, draft instructions, or private material.
Reject or warn, according to severity, when it contains:

- `Internal Review Package`
- claim cards
- audit notes
- manual tasks
- workflow notes

Also inspect for equivalent labels, review checklists, TODOs, prompt text,
editorial discussion, approval comments, and hidden HTML comments. A label
change does not make internal material public-facing.

A warning is acceptable only when the text is clearly intended as reader-facing
content and can be verified without guessing. Otherwise stop. Never copy
questionable internal material into HTML.

Unresolved private material, local filesystem paths in public `Sources`, private repository paths in public `Sources`, claims, citation markers, publication date, title,
description, or article body are `BLOCKED`. A derived read time may be
`PROVISIONAL` only when the calculation rule is explained and accepted.

Validate that the article supplies or allows reliable derivation of:

- title
- description or summary
- publication date
- article body
- read time, or enough public article text to calculate it consistently

Preserve FAQ, Sources, and unresolved screenshot placeholders as public article
sections when they are intentionally present.

## SBP-2 HTML Conversion

Convert the clean article into semantic static HTML in the configured
`publish_format`. If `publish_format` is unsupported or ambiguous, stop and ask
for clarification.

- Preserve exactly one H1 and the intended H2/H3 hierarchy.
- Preserve FAQ content with accessible headings and semantic question/answer
  structure consistent with the existing site.
- Preserve the Sources section, citations, and outbound links, but only when they are public reader-accessible references. Do not publish local filesystem paths or private repository paths.
- Preserve unresolved screenshot placeholders visibly and safely so they can be
  replaced later.
- Use paragraphs without first-line indentation.
- Use a readable article width by following existing site CSS. If no article
  width exists, add the smallest project-compatible local rule rather than
  redesigning the site.
- Reuse configured `css_paths` and `js_paths`; do not copy, replace, bundle, or
  add libraries without explicit approval.
- Escape text and attribute values safely.
- Preserve lists, blockquotes, code, tables, links, emphasis, and captions with
  semantic HTML.
- Keep heading IDs and anchor behavior compatible with existing conventions.
- Reuse configured footer files or existing footer markup without changing
  their content unless requested.

Use `templates/article-page-template.html`,
`templates/seo-meta-template.html`, and
`checklists/html-format-checklist.md` as fallback guidance. Existing project
conventions take precedence over generic templates.

## SBP-3 Blog Page Creation

Create:

`website_blog_path/[article_slug]/index.html`

The page should include:

- the site's existing document shell or static layout
- configured CSS and JavaScript references
- SEO metadata from SBP-6
- article header and public metadata
- semantic article body
- preserved FAQ, Sources, and screenshot placeholders
- the existing site footer

Use relative or absolute asset URLs according to the site's established
convention. Do not create alternate page formats, feeds, category pages,
sitemaps, or build artifacts unless explicitly requested.

For zero-build static sites that support direct `file://` preview, make
same-site navigation links point to explicit `index.html` files in generated
HTML, such as `blog/index.html`, `article-slug/index.html`, or
`../index.html#section`. Bare directory hrefs can open filesystem listings in
local preview. Keep canonical URLs, sitemap URLs, and deployed clean URLs in
their configured clean form.

## SBP-4 Blog Index Update

Update only `blog_index_path`, preserving its existing structure and unrelated
entries.

- Insert the new article newest-first.
- Determine ordering from the article publication date, not file modification
  time.
- Avoid duplicate slug, URL, canonical, or card entries.
- Categories are optional and must not be required.
- If the existing index uses categories, preserve them without inventing a new
  category.
- Follow the existing card markup or use
  `templates/blog-index-card-template.html` as fallback.

Each article card must include:

- title
- description
- date
- read time
- link

Ensure the card link resolves to the page created in SBP-3 and follows existing
trailing-slash and URL conventions.

When the site supports direct `file://` preview or has no local HTTP preview
requirement, the card's local `href` should point at the explicit article
`index.html` while SEO canonical metadata may still use the clean production
URL.

## SBP-5 Navigation Update

Add a Blog link only when the user or publishing config explicitly requests it.
An existing Blog link requires validation, not duplication.

When updating configured `navigation_files`:

- preserve existing anchor links and their targets
- preserve item order unless a requested placement is specified
- preserve desktop and mobile navigation structures
- check whether desktop and mobile navigation are duplicated in separate files
  or markup blocks
- check wrapping, overflow, collapsed-menu, focus-order, and tap-target risks
- preserve accessibility labels, menu controls, and current-page behavior
- avoid changing unrelated navigation or footer links

If adding the link creates a credible mobile navigation risk that cannot be
validated safely, report it and stop before making the navigation change. The
article page and index update may proceed only when that leaves the site
consistent.

An optional navigation change may be blocked independently without blocking an
otherwise safe article page and index update. Report the partial resume point
clearly.

Use `checklists/navigation-checklist.md`.

## SBP-6 SEO Metadata

Add or update the article page's:

- `<title>`
- meta description
- canonical URL
- Open Graph title
- Open Graph description

Build the canonical URL from `canonical_base_url` and the configured blog path
and slug rules. Do not guess production hosts or routes. Escape metadata
correctly and avoid duplicate tags.

If `canonical_base_url`, existing canonical tags, sitemap hosts, app domains,
or deployment notes disagree, stop before writing SEO metadata and ask for the
canonical domain decision. Do not publish pages with mixed canonical hosts.

Use the article's public title and description. If the description is missing,
derive a concise summary only from public article content and report that it was
derived. Follow existing site conventions for any metadata beyond this required
set; do not invent structured data or social-image rules.

## SBP-7 Local Preview Instructions

After file creation and checks, provide:

- `local_preview_command` exactly as configured
- every configured `local_preview_urls` entry relevant to the article and index
- the working directory when required by the command
- the files changed
- validation results and any unresolved visual checks
- a reminder to inspect the article page, index card, desktop navigation, and
  mobile navigation when changed

Do not invent or add a preview tool. If the command depends on an unavailable
existing tool, report that limitation rather than adding a dependency.

Missing or unverifiable preview instructions are `BLOCKED` for claiming local
preview readiness, but do not retroactively invalidate correctly generated
local files. Report that preview remains incomplete.

Remind the user that local edits do not affect production until the project's
commit, push, and deployment steps are deliberately performed. Summarize
`deploy_notes` as informational next-step context only. Do not execute those
steps automatically.

## Resource loading

- Use `checklists/pre-publish-checklist.md` for SBP-0 and SBP-1.
- Use `templates/article-page-template.html`,
  `templates/seo-meta-template.html`, and
  `checklists/html-format-checklist.md` for SBP-2, SBP-3, and SBP-6.
- Use `templates/blog-index-card-template.html` and the existing blog index for
  SBP-4.
- Use `checklists/navigation-checklist.md` for SBP-4 and SBP-5.
- Use `checklists/local-preview-checklist.md` for SBP-7.
