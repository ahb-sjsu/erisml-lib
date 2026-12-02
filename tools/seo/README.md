# Search metadata for erisml.org

`seo_site.py` runs in `.github/workflows/pages.yml` on every deploy, after the 14 Geometric
Series volumes are checked out and before `docs/` is uploaded. It works on the deployed tree
only; nothing it writes is committed.

What it adds, to each HTML page that lacks it (inside `<head>`, never in the body):

| Tag | Source |
|---|---|
| `<link rel="canonical">` | the page's path on erisml.org; `index.html` becomes its directory URL |
| `<meta name="description">` | the page's first paragraph of at least 80 characters, cut at 158; math, navigation, headers and footers are skipped |
| Open Graph and Twitter card | the page title and description; image `docs/assets/og/erisml-og.png` (1200 x 630) |
| JSON-LD (schema.org) | landing page: `WebSite` and the `BookSeries` with its 14 volumes; a volume's `index.html`: `Book`; a volume's other pages: `Chapter` (title "Chapter N…") or `WebPage`, part of their Book. Volumes and the author come from `docs/books.json`. |

It also writes `docs/sitemap.xml`, which `docs/robots.txt` names.

A page keeps its own tags: nothing is added that the page already declares. Pages under
`assets/`, `site/` (an old mirror of the home page, which declares its own canonical) and
hidden directories, pages marked `noindex`, redirects, `404.html` and fragments without
`</head>` are left alone and kept out of the sitemap. A marker comment makes a second run a
no-op.

Run it locally on a full checkout (submodules initialised) without writing:

    python3 tools/seo/seo_site.py docs --base https://erisml.org --dry-run

Tests: `tests/test_seo_site.py`.

The preview image is rendered from an HTML card with headless Chrome
(`--window-size=1200,630 --screenshot`). Re-render it if the series title or tagline changes.

Not done here, because it needs the owner's accounts: verify the site in Google Search
Console and Bing Webmaster Tools, and submit `https://erisml.org/sitemap.xml` there.
