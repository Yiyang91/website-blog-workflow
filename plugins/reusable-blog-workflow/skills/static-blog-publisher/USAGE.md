# Static Blog Publisher Usage

## What This Skill Does

`static-blog-publisher` takes a clean final article and prepares it as a static
website blog page. It:

1. validates a publishing config and final article
2. rejects internal review or audit material
3. converts public content into semantic HTML
4. creates `website_blog_path/[slug]/index.html`
5. updates the blog index newest-first
6. updates navigation only when requested
7. adds required SEO metadata
8. provides local preview instructions

It follows the target site's existing HTML, CSS, JavaScript, navigation,
footer, and URL conventions. It does not assume a framework or add one.

## Inputs

Provide:

- the path to a completed publishing config
- a clean, approved final article
- an article slug
- explicit instruction about whether to add a Blog navigation link
- approval before overwriting an existing page

The final article should provide:

- title
- description or summary
- publication date
- article body
- read time, or enough text to calculate it consistently
- optional FAQ
- optional Sources
- optional unresolved screenshot placeholders

It must not contain internal reviews, claim cards, audits, manual tasks, or
workflow notes.

## What A Publishing Config Is

A publishing config is a project-owned Markdown file describing how one static
website stores and previews blog content. It supplies:

- website and blog paths
- input article and slug
- CSS and JavaScript references
- navigation and footer sources
- canonical URL base
- output format
- local preview command and URLs
- informational deployment notes

The Skill reads the config before touching website files. It must not infer
missing paths from nearby folders or repository names.

## Create A Config For A New Project

1. Create a project-owned file such as `content/blog-publishing-config.md`.
2. Start from `config.example.md`.
3. Set `website_root` to the static site's root directory.
4. Set `website_blog_path` and `blog_index_path` inside that root.
5. Point to the approved final article.
6. Choose a safe URL slug.
7. List the site's existing CSS, JavaScript, navigation, and footer files.
8. Set the real canonical base URL.
9. Document an existing local preview command and relevant URLs.
10. Describe deployment only in `deploy_notes`; the Skill will not execute it.

Example for a fictional static website:

```markdown
# Static Blog Publishing Config

- project_name: Northstar Notes
- website_root: site/
- website_blog_path: site/blog/
- blog_index_path: site/blog/index.html
- final_article_input_path: content/final/editorial-review.md
- article_slug: editorial-review-workflow
- css_paths:
  - site/assets/site.css
  - site/assets/blog.css
- js_paths:
  - site/assets/navigation.js
- navigation_files:
  - site/includes/header.html
- footer_files:
  - site/includes/footer.html
- canonical_base_url: https://example.com
- local_preview_command: python3 -m http.server 8000 --directory site
- local_preview_urls:
  - http://localhost:8000/blog/
  - http://localhost:8000/blog/editorial-review-workflow/
- publish_format: static HTML
- deploy_notes: Production deployment is handled manually after review.
```

Commands and paths above are examples. Use the target project's existing
preview method rather than introducing a new one.

## Required And Optional Fields

The minimum required fields are defined by `SKILL.md`:

| Field | Purpose |
| --- | --- |
| `project_name` | Identifies the website project. |
| `website_root` | Defines the root boundary for website changes. |
| `website_blog_path` | Defines the directory containing blog pages. |
| `blog_index_path` | Identifies the blog listing page. |
| `final_article_input_path` | Points to the approved clean article. |
| `article_slug` | Determines the article directory and URL segment. |
| `css_paths` | Lists existing stylesheets to preserve or reference. |
| `js_paths` | Lists existing scripts to preserve or reference. |
| `navigation_files` | Lists navigation files that may be inspected or updated. |
| `footer_files` | Lists footer sources to reuse. |
| `canonical_base_url` | Supplies the production origin for canonical URLs. |
| `local_preview_command` | Supplies the project's existing preview command. |
| `local_preview_urls` | Lists article and index URLs to inspect locally. |
| `publish_format` | Defines the required static output format. |
| `deploy_notes` | Documents later human-controlled deployment steps. |

All minimum fields must be present. `css_paths`, `js_paths`,
`navigation_files`, and `footer_files` may be explicit empty lists when the
site genuinely does not use them. `deploy_notes` may say that deployment is
unknown or manual; it must not be silently invented.

Additional fields in `config.example.md` are optional enhancements unless the
project adopts them as required. Examples include approval status, frontmatter
schema, reference pages, URL rules, social metadata, index selectors,
validation commands, overwrite policy, and allowed output paths.

## Prompt Codex To Use The Skill

The most reliable trigger is the explicit Skill name:

```text
$static-blog-publisher

Publishing config:
content/blog-publishing-config.md

Convert the configured clean final article into a static blog page, update the
blog index newest-first, add the required SEO metadata, and provide local
preview instructions.

Do not add a Blog navigation link.
Do not add dependencies or a build process.
Do not commit, push, deploy, or publish.
```

Codex may also select this Skill automatically when a request clearly asks to
convert a clean final article into static HTML and update a local blog index.
Use explicit invocation whenever website files may change.

## When Information Is Missing

The Skill reports `READY`, `PROVISIONAL`, or `BLOCKED`.

- `BLOCKED` pauses before website changes when required paths, article content,
  approval, canonical URL, site conventions, or overwrite decisions are
  missing.
- `PROVISIONAL` offers a reversible formatting default and waits for approval.
- An optional navigation update may be blocked independently while a safe
  article and index update continue.
- After you answer, the Skill validates the information and resumes from the
  paused stage.
- Every result includes an exact `Next action`, such as the reply needed to
  resolve a path conflict or the configured local preview command.

To request a navigation update:

```text
Use the static-blog-publisher Skill with
content/blog-publishing-config.md. Publish the configured final article to local
static files and add a Blog navigation link if one does not already exist.
Preserve all existing anchor links and check desktop and mobile navigation.
Do not push or deploy.
```

## Example: Running From A Final Article

```text
Use the static-blog-publisher Skill.

Config: content/blog-publishing-config.md
Final article: content/final/editorial-review.md
Slug: editorial-review-workflow

Validate that the article contains only public-facing content, create
site/blog/editorial-review-workflow/index.html, update the configured blog
index, and return the preview command and URLs. Do not publish.
```

The paths in the prompt must agree with the publishing config. If they conflict,
Codex should stop and ask which source is authoritative.

## Example: Feelune

Feelune can use the same publisher by keeping all website paths and conventions
in a Feelune-owned publishing config:

```text
Use the static-blog-publisher Skill.
Read the Feelune publishing config at ops/blog/feelune-publishing-config.md.
Use the clean final article specified there.

Create only the local static article page and blog index update. Preserve the
existing site styles, scripts, navigation anchors, and footer. Return local
preview instructions. Do not commit, push, deploy, or publish.
```

Feelune is only an example consumer. The reusable Skill must not contain
Feelune-specific paths, layouts, product claims, or publishing assumptions.

## Expected Output Files

Expected local changes are:

- `website_blog_path/[article_slug]/index.html`
- the configured `blog_index_path`
- configured navigation files, only when a Blog link was explicitly requested

The article page should preserve:

- H1/H2/H3 hierarchy
- FAQ
- Sources and citations
- unresolved screenshot placeholders
- required SEO metadata
- existing CSS, JavaScript, and footer conventions

The Skill also reports the exact preview command, preview URLs, changed files,
validation results, and unresolved visual checks. It does not generate a
deployment artifact unless explicitly requested.

## Checks Before Publishing

Review locally before any production action:

- article title, description, date, read time, and link
- canonical URL and Open Graph metadata
- heading hierarchy, paragraph spacing, and readable article width
- FAQ, Sources, links, lists, images, and screenshot placeholders
- index ordering and duplicate entries
- index card title, description, date, read time, and link
- desktop and mobile navigation when changed
- existing anchor links, footer, CSS, and JavaScript behavior
- narrow-screen layout, overflow, focus order, and menu controls
- absence of internal reviews, audits, claim cards, TODOs, and workflow notes
- local preview and any existing HTML validation

Only proceed with the project's deliberate commit, push, and deploy workflow
after human approval.

## What The Skill Never Does Automatically

The Skill must never automatically:

- infer missing website paths or production URLs
- introduce a build process
- add packages, libraries, or dependencies
- change substantive article claims
- include internal notes on public pages
- add a Blog navigation link unless requested
- overwrite an existing article without approval
- rewrite unrelated website, navigation, footer, CSS, or JavaScript files
- start a persistent server without a request
- commit or push to GitHub
- deploy or publish

## Current Limitations

- The Skill currently creates hand-authored static HTML at
  `website_blog_path/[article_slug]/index.html`.
- It is not a direct publisher for WordPress, Ghost, Webflow, Notion CMS, or
  other API- or database-backed systems.
- It does not automatically emit framework-native content for Next.js, Astro,
  Hugo, Jekyll, or similar generators.
- It does not introduce a build process, package, dependency, theme system,
  feed, sitemap, category system, or media pipeline.
- It preserves unresolved screenshot placeholders but does not create or upload
  production assets.
- A non-static target requires a separate publisher Skill or an explicit,
  reviewed extension of this one.
