# Config Validation Checklist

- [ ] Downstream required keys are present.
- [ ] Missing values use explicit `MISSING` markers.
- [ ] List values use valid explicit lists, including empty lists when intended.
- [ ] Paths are unambiguous, safe, and project-relative or absolute.
- [ ] Proposed future paths are labeled provisional.
- [ ] Source paths exist or are marked missing.
- [ ] Output paths do not overwrite existing configs without approval.
- [ ] Content outputs do not point into live website paths unintentionally.
- [ ] Publishing paths remain inside `website_root`.
- [ ] Canonical URL, preview command, and deployment notes are evidence-backed.
- [ ] No unresolved canonical-domain conflict exists in a READY publishing
      config.
- [ ] Forbidden claims and claim boundaries do not conflict silently.
- [ ] No unsupported product claim appears in either config.
- [ ] Validation status is pass, provisional, missing, or blocked.
- [ ] Citation style is the fixed workflow default and is not unresolved.
- [ ] One consolidated workflow-status report contains validation and unresolved items.
- [ ] Every human decision names its exact workflow-status section path.
- [ ] The workflow-status report ends with one concrete `Next action`.
