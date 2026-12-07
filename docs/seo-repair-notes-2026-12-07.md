# Technical SEO work — December 7, 2026

## What Google's current report actually says

Search Console URL-prefix property: `https://www.haulbrosmoving.com/`. Settings explicitly reports **You are a verified owner**, with valid robots.txt. The Page Indexing report last updated December 3 shows **247 indexed / 51 excluded URLs**: 39 redirects, nine historical 404s, one alternate canonical, one intentional noindex (customer portal), and one discovered article (`/blog/moving-to-arlington-va-2027/`). The overview reports 106 HTTPS pages and zero non-HTTPS pages. Its counts can differ from the current 219 canonical URLs because Google retains historical URLs and updates asynchronously.

The 39 redirect URLs and alternate canonical should not be forced into the index. Private customer pages must remain noindex and protected by existing application access controls. The old nine 404 URLs were previously repaired to immediate redirect pages; validation needs Google to recrawl them. A sitemap and technical eligibility do not guarantee indexing.

## Implementation

- Retained and validated the correct `/robots.txt`; it allows crawling and references the canonical XML sitemap. Do not block the portal in robots.txt: Google needs to crawl its noindex instruction. Robots rules are not access control.
- Rebuilt `/sitemap.xml` from 219 self-canonical public pages. Redirects, customer profiles, auth callbacks and the real 404 page are excluded. Existing honest lastmod values are preserved.
- Confirmed unique nonempty titles/descriptions, one H1 and a sequential heading outline on every public page. No unnecessary title rewrites or keyword stuffing.
- Added missing Open Graph previews on 91 pages; completed social metadata and checked preview assets.
- Repaired four nonexistent image references and one corrupt image file. Added real dimensions and responsive sources; kept meaningful existing alt text. All public-page images decode successfully.
- Generated modern WebP delivery assets for all 253 raster source paths, deduplicated to 171 unique images. Full-size assets total 30,348,280 bytes versus 209,311,048 unique original bytes (85.5% smaller). Additional 480/960-width variants serve smaller viewports. Original image URLs remain available for compatibility; the original archive files are not represented as newly compressed downloads.
- Replaced runtime Tailwind CDN compilation with a pinned, prebuilt stylesheet (~34 KB before transfer compression). Hosted a version-pinned icon library locally and initialized missing icons on older article templates. Moved article font discovery from CSS import into HTML and added preconnections.
- Kept above-the-fold hero images eager/high priority and lower-page photos lazy. Added sizing, focus, reduced-motion and small-screen safeguards. Resolved old article disclosure styles affecting shared mobile navigation.
- Normalized internal links to established canonical paths, removed index.html/duplicate aliases from navigation, consolidated seven obsolete navigation/fragment pages with immediate redirects, fixed incorrect Terms of Service links, and added two contextual discovery links to the Arlington article. Existing case-sensitive location slugs remain stable to avoid an unplanned URL migration on GitHub Pages.
- Added a real, noindex 404 page with useful recovery links.
- Preserved valid WebPage, Service, BreadcrumbList, BlogPosting, Organization and WebSite schema. No invented ratings, locations or blanket FAQ rich-result claims.
- Checked 106 public external reference URLs. One confirmed broken military fact-sheet URL was replaced with current official personal-property guidance. Forty sites blocked/rate-limited/timed out automated requests; these remain explicitly unverified, rather than being incorrectly removed as broken.

## Verification and limits

The repeatable technical audit checks all 219 public pages, including internal targets/fragments, redirect-free navigation, metadata, headings, image files/variants and no orphan pages. Structured-data validation also covers all 219. Existing estimate calculation, inventory volume and portal authorization tests pass.

Browser checks covered desktop Fairfax and mobile homepage/Fairfax/Arlington, image loading, menu expansion and 390px overflow. No real leads or customer data were submitted. A small-screen image source was confirmed to select the 480px variant.

Core Web Vitals: Search Console currently reports no mobile/desktop field data, so this work does not claim a measured LCP, INP or CLS score. The changes reduce known loading, layout-shift and browser execution costs. Field improvements must be assessed once sufficient real visits accumulate. The host controls cache headers, Brotli/gzip and HTTP redirects; no unsupported `.htaccess` or `_redirects` files were added. Live HTTP redirects to HTTPS with HTTP 301; Google ownership verification is retained.

See [backlink strategy](backlink-strategy-2026-12-07.md) for the 90-day plan. No outreach or backlink purchase has been performed.

Sources: [Google indexing requirements](https://developers.google.com/search/docs/essentials/technical), [sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap), [noindex guidance](https://developers.google.com/search/docs/crawling-indexing/block-indexing), [LCP optimization](https://web.dev/articles/optimize-lcp/).

## Completed Search Console actions

After deployment, Google displayed **Sitemap submitted successfully** for the resubmitted XML sitemap. The nine old 404 URLs now show **Validation started — Started: 12/7/26**. The Arlington article displayed **Indexing requested** with confirmation that it was added to a priority crawl queue. This confirms the request, not that indexing has completed. All 219 live public HTML pages were compared byte-for-byte with the tested deployed source and matched. Details are recorded in `search-console-actions-2026-12-07.json` and `live-seo-verification-2026-12-07.json`.
