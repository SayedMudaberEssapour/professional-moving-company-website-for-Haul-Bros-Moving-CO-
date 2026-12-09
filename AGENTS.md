# Haul Bros website workflow

The owner reviews and publishes changes personally from the local VS Code project. Save edits locally and report the files and checks. Do not push Git commits, deploy the site, or submit indexing requests for unpublished changes unless the user explicitly asks you to publish or perform that action.

Preserve the established black-and-gold design and existing canonical URL paths. Avoid speculative ZIP-code coverage, invented local offices, keyword stuffing and ranking guarantees. Public pages must remain crawlable; private customer profiles and authentication callbacks must remain noindex and protected by the existing access controls.

Technical checks: install `scripts/requirements-seo.txt` in an isolated Python environment, run `scripts/audit-technical-seo.py --report docs/technical-seo-audit-YYYY-MM-DD.json` and `scripts/validate-structured-data.py`. Rebuild Tailwind with `npm run build:css` only when utility classes change. Keep historical audit files intact.
