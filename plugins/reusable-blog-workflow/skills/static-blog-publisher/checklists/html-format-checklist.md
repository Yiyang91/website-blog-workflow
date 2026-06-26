# HTML Format Checklist

- [ ] The output follows the site's existing document or layout convention.
- [ ] HTML has one logical `h1` and sequential heading levels.
- [ ] Paragraphs, lists, blockquotes, code, tables, links, and citations use
      semantic elements.
- [ ] Text and attribute values are escaped according to configuration.
- [ ] Links preserve intended destinations and external-link rules.
- [ ] Same-site static links are safe for direct `file://` preview when
      applicable: generated HTML uses explicit `index.html` hrefs for local
      navigation while canonical and sitemap URLs remain clean production URLs.
- [ ] Images, when configured, have valid paths, dimensions if required, and
      useful alternative text.
- [ ] Title, description, canonical, social metadata, and structured data follow
      configured rules.
- [ ] Canonical URL, Open Graph URL, sitemap host, and configured production
      host do not conflict.
- [ ] Dates, author display, language, and locale are consistent.
- [ ] Shared classes, wrappers, includes, scripts, and styles match references.
- [ ] No template token or Markdown syntax remains unintentionally.
- [ ] Configured validation/build commands pass, or failures are reported.
