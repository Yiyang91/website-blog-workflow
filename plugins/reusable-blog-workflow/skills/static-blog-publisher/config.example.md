# Static Blog Publisher Configuration

Copy this file to a project-owned path and replace placeholders. The required
fields match the contract in `SKILL.md`.

## Required Project And Input Fields

- `project_name`: Website project name
- `final_article_input_path`: Approved clean final article
- `article_slug`: Safe URL and directory segment
- `publish_format`: Must describe the supported static output, normally `static HTML`

## Required Website Paths

- `website_root`: Static website root
- `website_blog_path`: Blog directory inside `website_root`
- `blog_index_path`: Blog index file inside `website_root`
- `css_paths`: Existing stylesheet paths; may be `[]`
- `js_paths`: Existing JavaScript paths; may be `[]`
- `navigation_files`: Navigation files to inspect or update; may be `[]`
- `footer_files`: Footer files to reuse; may be `[]`

The article destination is:
`website_blog_path/[article_slug]/index.html`.

## Required URL And Preview Fields

- `canonical_base_url`: Verified production origin
- `local_preview_command`: Existing project preview command
- `local_preview_urls`: Article and index URLs to inspect
- `deploy_notes`: Informational manual deployment notes

## Optional Enhancements

- `reference_article_paths`: Existing pages that define site conventions
- `layout_or_include_paths`: Shared layout or include files
- `asset_root`: Existing asset root
- `content_locale`: Article language and region
- `frontmatter_schema`: Input metadata contract
- `trailing_slash_policy`: URL convention
- `date_format`: Display convention
- `author_display_rule`: Author convention
- `default_article_image`: Path, URL, or `none`
- `html_sanitization_or_escape_rules`: Project-specific escaping rules
- `index_ordering_rule`: Defaults to newest-first
- `index_insertion_marker_or_selector`: Safe insertion location
- `index_pagination_rule`: May be `none`
- `navigation_update_rule`: Defaults to no change unless requested
- `html_validation_command`: Existing command or `none`
- `preview_working_directory`: Directory for `local_preview_command`
- `allowed_output_paths`: Additional output boundaries
- `overwrite_policy`: Recommended `never without approval`
- `publish_policy`: Must state `never push or publish automatically`

