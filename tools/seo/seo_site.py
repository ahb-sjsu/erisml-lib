#!/usr/bin/env python3
"""Search-engine metadata for erisml.org, applied at deploy time to the docs/ tree.

GitHub Pages serves docs/ with the 14 Geometric Series volumes checked out from their
built ``site`` branches (.github/workflows/pages.yml). Those pages are built in 14 repos
by two different builders and carry a <title> and, on some, a description; nothing tells a
search engine which URL is canonical, what a shared link should preview, or that a volume
is a book in a series. Rather than change 14 builders and republish 14 volumes, this step
runs on the checked-out tree just before upload and:

* adds, to every HTML page that lacks it, inside <head> only:
  - <link rel="canonical"> (a directory URL for index.html);
  - <meta name="description">, from the page's first substantial paragraph;
  - Open Graph and Twitter card tags (title, description, URL, site name, type, image);
  - schema.org JSON-LD: the site, the series and its author on the landing page, a Book
    on each volume's index page (from docs/books.json), and a Chapter or WebPage linked to
    its Book on the volume's other pages;
* writes docs/sitemap.xml listing every indexable page.

A page is left alone (and kept out of the sitemap) when it has no </head>, is marked
noindex, is a redirect, or lies under an excluded directory. Bodies are never changed.
Running it twice changes nothing: a marker comment records that a page was processed, and
each tag is added only if the page does not already have one.

    python3 tools/seo/seo_site.py docs --base https://erisml.org [--dry-run]
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote

MARKER = "<!-- seo: tools/seo/seo_site.py -->"
EXCLUDE_DIRS = {"assets", "site", "node_modules", ".git", "__pycache__"}
DESC_MIN, DESC_MAX = 80, 158
OG_IMAGE = "assets/og/erisml-og.png"  # 1200 x 630, relative to the site root
SITE_NAME = "ErisML · Geometric Series"
AUTHOR_SAME_AS = [
    "https://orcid.org/0009-0003-2599-6158",
    "https://github.com/ahb-sjsu",
]
SKIP_TEXT_IN = {
    "script",
    "style",
    "nav",
    "noscript",
    "svg",
    "header",
    "footer",
    "button",
}


class PageScan(HTMLParser):
    """What the head already declares, and the text of the body's paragraphs."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.h1 = ""
        self.description = None
        self.noindex = False
        self.redirect = False
        self.has = set()  # canonical, og:title, ..., ld+json
        self.paragraphs: list[str] = []
        self._in_title = self._in_h1 = False
        self._skip = 0  # depth inside elements whose text is not prose
        self._math = 0  # depth inside KaTeX/TeX spans
        self._p: list[str] | None = None
        self._stack: list[tuple[str, bool]] = []

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        cls = a.get("class", "")
        if tag == "title":
            self._in_title = True
        elif tag == "h1" and not self.h1:
            self._in_h1 = True
        elif tag == "meta":
            name = a.get("name", "").lower()
            prop = a.get("property", "").lower()
            if name == "description" and a.get("content", "").strip():
                self.description = a["content"].strip()
            if name == "robots" and "noindex" in a.get("content", "").lower():
                self.noindex = True
            if a.get("http-equiv", "").lower() == "refresh":
                self.redirect = True
            for key in (name, prop):
                if key.startswith(("og:", "twitter:")):
                    self.has.add(key)
        elif tag == "link" and "canonical" in a.get("rel", "").lower().split():
            self.has.add("canonical")
        elif tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self.has.add("ld+json")
        if tag in ("meta", "link", "br", "img", "hr", "input"):
            return  # void elements: no end tag follows
        mathy = tag == "span" and ("math" in cls.split() or "katex" in cls)
        skip = tag in SKIP_TEXT_IN
        self._stack.append((tag, mathy or skip))
        if mathy:
            self._math += 1
        if skip:
            self._skip += 1
        if tag == "p" and self._p is None:
            self._p = []

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "h1":
            self._in_h1 = False
        if tag == "p" and self._p is not None:
            text = clean(" ".join(self._p))
            if text:
                self.paragraphs.append(text)
            self._p = None
        # pop back to the matching start tag (HTML in the wild is not always well nested)
        for i in range(len(self._stack) - 1, -1, -1):
            if self._stack[i][0] == tag:
                for t, counted in self._stack[i:]:
                    if counted:
                        if t in SKIP_TEXT_IN:
                            self._skip -= 1
                        else:
                            self._math -= 1
                del self._stack[i:]
                break

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._in_h1:
            self.h1 += data
        if self._p is not None and not self._skip and not self._math:
            self._p.append(data)


def clean(s: str) -> str:
    """Collapse whitespace, and drop the space that joining inline elements leaves before
    punctuation ("see Observation ." -> "see Observation.")."""
    s = re.sub(r"\s+", " ", s).strip()
    return re.sub(r" ([.,;:!?])(?=\s|$)", r"\1", s)


def make_description(paragraphs: list[str]) -> str | None:
    for p in paragraphs:
        if len(p) >= DESC_MIN and p.count("\\") < 3:
            if len(p) <= DESC_MAX:
                return p
            cut = p[: DESC_MAX - 1].rsplit(" ", 1)[0].rstrip(",;:")
            return cut + "…"
    return None


def page_url(base: str, rel: Path) -> str:
    parts = list(rel.parts)
    if parts[-1] == "index.html":
        parts = parts[:-1]
        path = "/".join(quote(p) for p in parts)
        return f"{base}/{path}/" if path else f"{base}/"
    return f"{base}/" + "/".join(quote(p) for p in parts)


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def ld(obj: dict) -> str:
    text = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    text = text.replace(
        "</", "<\\/"
    )  # a "</script>" inside a string must not end the block
    return '<script type="application/ld+json">' + text + "</script>"


def structured_data(
    rel: Path, url: str, title: str, desc: str | None, base: str, books: dict
):
    """(og:type, [JSON-LD objects]) for a page."""
    author = {"@type": "Person", "name": books["author"], "sameAs": AUTHOR_SAME_AS}
    series = {
        "@type": "BookSeries",
        "name": books["series_title"],
        "description": books.get("series_tagline", ""),
        "url": f"{base}/",
        "author": author,
    }
    vols = {v["slug"]: v for v in books["volumes"]}
    parts = rel.parts
    if parts == ("index.html",):
        series["hasPart"] = [
            {
                "@type": "Book",
                "name": v["title"],
                "alternativeHeadline": v.get("subtitle", ""),
                "position": v["number"],
                "url": page_url(base, Path(v["href"])),
            }
            for v in books["volumes"]
        ]
        site = {
            "@type": "WebSite",
            "name": "ErisML",
            "url": f"{base}/",
            "description": desc or "",
            "publisher": author,
        }
        return "website", [{"@context": "https://schema.org", "@graph": [site, series]}]
    if len(parts) >= 2 and parts[0] in vols:
        v = vols[parts[0]]
        book = {
            "@type": "Book",
            "name": v["title"],
            "alternativeHeadline": v.get("subtitle", ""),
            "author": author,
            "url": page_url(base, Path(v["href"])),
            "inLanguage": "en",
            "isAccessibleForFree": True,
            "position": v["number"],
            "isPartOf": {
                "@type": "BookSeries",
                "name": books["series_title"],
                "url": f"{base}/",
            },
        }
        if parts[1:] == ("index.html",):
            if desc:
                book["description"] = desc
            return "book", [{"@context": "https://schema.org", **book}]
        kind = "Chapter" if re.match(r"\s*Chapter\s+\d+", title) else "WebPage"
        page = {
            "@context": "https://schema.org",
            "@type": kind,
            "name": title,
            "url": url,
            "isPartOf": {k: book[k] for k in ("@type", "name", "url")},
        }
        if kind == "Chapter":
            page["author"] = author
        return "article", [page]
    return "website", []


def head_block(
    scan: PageScan, rel: Path, base: str, books: dict, has_image: bool
) -> tuple[str, str | None]:
    url = page_url(base, rel)
    title = clean(scan.title) or clean(scan.h1) or rel.stem
    desc = (
        clean(scan.description)
        if scan.description
        else make_description(scan.paragraphs)
    )
    og_type, graphs = structured_data(rel, url, title, desc, base, books)
    image = f"{base}/{OG_IMAGE}" if has_image else None
    tags = [MARKER]
    if "canonical" not in scan.has:
        tags.append(f'<link rel="canonical" href="{esc(url)}">')
    if desc and not scan.description:
        tags.append(f'<meta name="description" content="{esc(desc)}">')
    og = {
        "og:title": title,
        "og:description": desc,
        "og:url": url,
        "og:type": og_type,
        "og:site_name": SITE_NAME,
        "og:image": image,
        "og:image:width": "1200" if image else None,
        "og:image:height": "630" if image else None,
        "og:locale": "en_US",
    }
    for k, v in og.items():
        if v and k not in scan.has:
            tags.append(f'<meta property="{k}" content="{esc(v)}">')
    tw = {
        "twitter:card": "summary_large_image" if image else "summary",
        "twitter:title": title,
        "twitter:description": desc,
        "twitter:image": image,
    }
    for k, v in tw.items():
        if v and k not in scan.has:
            tags.append(f'<meta name="{k}" content="{esc(v)}">')
    if "ld+json" not in scan.has:
        tags.extend(ld(g) for g in graphs)
    return "\n".join(tags) + "\n", desc


def indexable(rel: Path) -> bool:
    return not any(p in EXCLUDE_DIRS or p.startswith(".") for p in rel.parts[:-1])


def process(root: Path, base: str, dry_run: bool = False) -> dict:
    books = json.loads((root / "books.json").read_text(encoding="utf-8"))
    has_image = (root / OG_IMAGE).is_file()
    stats = {"pages": 0, "tagged": 0, "already": 0, "skipped": 0, "described": 0}
    urls = []
    for path in sorted(root.rglob("*.html")):
        rel = path.relative_to(root)
        if not indexable(rel) or rel.name == "404.html":
            continue
        stats["pages"] += 1
        text = path.read_text(encoding="utf-8", errors="surrogateescape")
        m = re.search(r"</head\s*>", text, re.I)
        scan = PageScan()
        try:
            scan.feed(text)
            scan.close()
        except Exception as e:  # a page the parser cannot read is left alone
            print(f"skip (parse error {e.__class__.__name__}): {rel}", file=sys.stderr)
            stats["skipped"] += 1
            continue
        if not m or scan.noindex or scan.redirect:
            stats["skipped"] += 1
            continue
        urls.append(page_url(base, rel))
        if MARKER in text[: m.start()]:
            stats["already"] += 1
            continue
        block, desc = head_block(scan, rel, base, books, has_image)
        if desc and not scan.description:
            stats["described"] += 1
        stats["tagged"] += 1
        if not dry_run:
            out = text[: m.start()] + block + text[m.start() :]
            path.write_text(out, encoding="utf-8", errors="surrogateescape")
    sitemap = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    sitemap += [f"  <url><loc>{html.escape(u)}</loc></url>" for u in sorted(set(urls))]
    sitemap.append("</urlset>")
    stats["sitemap_urls"] = len(set(urls))
    if not dry_run:
        (root / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")
    return stats


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("root", help="the site root (docs/)")
    ap.add_argument("--base", default="https://erisml.org")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    stats = process(Path(a.root), a.base.rstrip("/"), a.dry_run)
    print(json.dumps(stats))


if __name__ == "__main__":
    main()
