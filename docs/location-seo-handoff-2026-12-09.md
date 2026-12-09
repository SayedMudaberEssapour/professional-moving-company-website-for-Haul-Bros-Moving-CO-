# Moving-location SEO review — December 9, 2026

## Saved locally for owner review

Updated all **70 public moving-location pages** in the existing VS Code project. Nothing has been committed, pushed, deployed, or resubmitted to Google in this round. The previous live version remains published. The local preview is available while the preview server is running at `http://127.0.0.1:8765/Locations/Fairfax/`.

### Content and format

- Each page has a location-specific “Local Movers in [location, state]” H1 and title, a unique location-based description, matching Open Graph/Twitter metadata and updated service schema.
- Natural service language covers local movers, moving companies, moving within the community, apartment movers, packing, commercial moving and loading help. Added practical FAQs for comparing nearby movers and confirming addresses/ZIP codes.
- Existing geography and property-access guidance is preserved. Corrected the duplicated Washington, D.C., DC wording. Added Stafford county context supported by its official GIS map.
- No speculative ZIP coverage, false city offices, hidden keyword lists, keyword meta tags or invented ratings were added. Postal codes are not assumed to match municipality limits; readers can use the official USPS lookup and provide exact addresses.
- Added direct commercial-moving and labor-only links. Each quote form identifies its actual location page; existing submission/profile behavior is preserved.
- The same HTML template, styles, photos, prices and brand treatment remain in place. Shorter headings fit mobile screens more comfortably.

## Technical verification

The technical audit covers **all 219 public pages**, not only location pages: no reported errors, no orphan pages, one H1 per page, sequential headings, unique titles/descriptions, valid self-canonicals, valid schema JSON, valid internal links/fragments and image files/variants with alt text and dimensions. Structured-data validation also passed for all 219 pages. See `technical-seo-audit-2026-12-09.json`.

The XML sitemap retains the 219 canonical public URLs, including all 70 location pages with a true modification date of December 9. The existing standard `/robots.txt` is valid and references that sitemap. Customer profiles, auth callbacks, redirect aliases and the 404 page remain outside the sitemap; private-page noindex remains intact.

Existing responsive WebP assets, width/height, eager high-priority hero photos, lazy lower-page photos, compiled Tailwind CSS and local pinned icons remain in use. There are no new images to recompress. Original image URLs remain for compatibility. No CSS rebuild was needed because the new content uses existing styles.

Desktop Fairfax and mobile Fairfax, Bethesda, Washington, DC, Stafford, West Springfield and Woodbridge were checked. No horizontal overflow or broken loaded images at 390px. Woodbridge also passed a 320px viewport check. The mobile menu expanded correctly, and the hero selected its 480px image variant. No real leads were submitted.

The public HTTP/apex variants were checked read-only and resolve successfully to `https://www.haulbrosmoving.com/`. Existing URL casing and established slugs were retained to avoid an unnecessary migration. GitHub Pages controls server redirects; no unsupported redirect configuration was added.

## Search Console — read-only check

Settings still reports **You are a verified owner** and valid robots.txt. The overview currently shows **247 indexed / 51 excluded URLs**, **109 HTTPS / 0 non-HTTPS pages**, and **108 valid / 0 invalid breadcrumb items**. Core Web Vitals still has insufficient field data, so no measured LCP/INP/CLS score is claimed. These are observations of the live site, not proof that the unpublished local changes have been indexed.

No sitemap submission or indexing requests were made for this unpublished work. After the owner publishes, the existing sitemap URL remains the correct one. Google will need to recrawl; indexing and first-page rankings cannot be guaranteed. The earlier 404 validation and Arlington indexing request are recorded in the December 7 notes.

## Review and publish yourself

1. Open the repository in VS Code and review Source Control changes. Compare the Fairfax, Washington, DC and Stafford pages first.
2. Use the local preview to review layout and wording. All new files are saved; publishing is a separate owner action.
3. Publish the reviewed files through your usual GitHub Pages workflow when ready, including the updated sitemap.
4. After deployment, check a live page and the sitemap in Search Console. Do not remove expected redirects or private-page exclusions merely to reduce its exclusion count.

The [location backlink plan](location-backlink-plan-2026-12-09.md) is ready for owner-led outreach. No outreach has been sent.

Sources: [Google keyword-stuffing policy](https://developers.google.com/search/docs/essentials/spam-policies#keyword-stuffing), [Google people-first content guidance](https://developers.google.com/search/docs/fundamentals/creating-helpful-content), [USPS ZIP boundaries](https://faq.usps.com/s/article/ZIP-Code-The-Basics), [USPS address lookup](https://tools.usps.com/zip-code-lookup.htm), and [Stafford County GIS map](https://cdn.staffordcountyva.gov/Board%20of%20Supervisors/redistricting%20process/Stafford_County_Election_Districts-031522.pdf).
