"""tools/seo/seo_site.py: the deploy-time search metadata for erisml.org.

Builds a small site tree with the same shapes as docs/ (a landing page, a volume with an
index and a chapter, an encyclopedia page with a minified head, excluded directories, a
noindex page, a page that already declares its own tags) and checks what is added, what is
left alone, and that page bodies and a second run are untouched.
"""

from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path

import pytest

SPEC = importlib.util.spec_from_file_location(
    "seo_site", Path(__file__).resolve().parents[1] / "tools" / "seo" / "seo_site.py"
)
seo = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(seo)

BASE = "https://erisml.org"
LONG = (
    "Moral reasoning has a geometry: obligations are vectors, interests are covectors, and a "
    "verdict is what is left when a tensor is contracted to a scalar, at some cost in residue."
)


def page(title, body, head_extra=""):
    return (
        f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="UTF-8">\n'
        f"<title>{title}</title>\n{head_extra}</head>\n<body>\n{body}\n</body>\n</html>\n"
    )


@pytest.fixture()
def site(tmp_path):
    root = tmp_path / "docs"
    files = {
        "books.json": json.dumps(
            {
                "series_title": "Geometric Series",
                "series_tagline": "Applying differential geometry to the human sciences",
                "author": "Andrew H. Bond",
                "volumes": [
                    {
                        "number": 2,
                        "slug": "book",
                        "title": "Geometric Ethics",
                        "subtitle": "The Mathematical Structure of Moral Reasoning",
                        "href": "book/index.html",
                    },
                    {
                        "number": 5,
                        "slug": "geometric-law",
                        "title": "Geometric Law",
                        "subtitle": "Symmetry and Invariance",
                        "href": "geometric-law/index.html",
                    },
                ],
            }
        ),
        "index.html": page(
            "Geometric Ethics &mdash; Home",
            "<p>Short.</p>",
            '<meta name="description" content="The landing page.">\n',
        ),
        "book/index.html": page(
            "Contents &mdash; Geometric Ethics",
            '<header class="book-hero"><p>Book 2 of the Geometric Series, a header line that is long '
            "enough to be mistaken for prose if headers were read.</p></header>\n"
            f"<p>{LONG}</p>",
        ),
        "book/chapter-1-intro.html": page(
            "Chapter 1: Introduction &mdash; Geometric Ethics",
            "<nav><p>Navigation text that is long enough to count but is navigation and must be "
            "skipped by the description.</p></nav>\n"
            '<p>We write <span class="math inline">\\Delta^{2} = \\{p \\geq 0\\}</span> for the '
            "simplex of probability vectors over three outcomes, and we use it throughout this "
            "chapter as the first example of a moral manifold with a boundary.</p>",
        ),
        "geometric-law/notes.html": page(
            "Notes &mdash; Geometric Law", f"<p>{LONG}</p>"
        ),
        "encyclopedia/term.html": (
            '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>a term</title>'
            f"</head><body><p>{LONG}</p></body></html>"
        ),
        "assets/widget.html": page("Widget", f"<p>{LONG}</p>"),
        "site/index.html": page("Mirror", f"<p>{LONG}</p>"),
        "private.html": page(
            "Private", f"<p>{LONG}</p>", '<meta name="robots" content="noindex">\n'
        ),
        "own.html": page(
            "Own tags",
            f"<p>{LONG}</p>",
            '<link rel="canonical" href="https://example.org/own">\n'
            '<meta property="og:title" content="Mine">\n',
        ),
        "wrapped.html": page(
            "Wrapped",
            "<p>Short.</p>",
            '<meta name="description" content="Chapter\n8: Stratification, from Geometric Ethics .">\n',
        ),
        "fragment.html": f"<p>{LONG}</p>",
        "404.html": page(
            "Not found", "<p>No.</p>", '<meta name="robots" content="noindex">\n'
        ),
    }
    for rel, text in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    return root


def head_of(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    return text[: re.search(r"</head\s*>", text, re.I).start()]


def body_of(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    return text[re.search(r"</head\s*>", text, re.I).start() :]


def ld_objects(path: Path) -> list[dict]:
    return [
        json.loads(m)
        for m in re.findall(
            r'<script type="application/ld\+json">(.*?)</script>', head_of(path), re.S
        )
    ]


def test_urls_and_exclusions(site):
    stats = seo.process(site, BASE)
    urls = re.findall(
        r"<loc>(.*?)</loc>", (site / "sitemap.xml").read_text(encoding="utf-8")
    )
    assert urls == sorted(
        [
            f"{BASE}/",
            f"{BASE}/book/",
            f"{BASE}/book/chapter-1-intro.html",
            f"{BASE}/encyclopedia/term.html",
            f"{BASE}/geometric-law/notes.html",
            f"{BASE}/own.html",
            f"{BASE}/wrapped.html",
        ]
    )
    assert stats["sitemap_urls"] == 7
    # excluded directories, noindex, the 404 page and a fragment without </head> are untouched
    for rel in (
        "assets/widget.html",
        "site/index.html",
        "private.html",
        "fragment.html",
    ):
        assert seo.MARKER not in (site / rel).read_text(encoding="utf-8"), rel
    assert seo.MARKER not in (site / "404.html").read_text(encoding="utf-8")


def test_canonical_and_description(site):
    seo.process(site, BASE)
    head = head_of(site / "book" / "index.html")
    assert f'<link rel="canonical" href="{BASE}/book/">' in head
    desc = re.search(r'<meta name="description" content="([^"]*)">', head).group(1)
    assert desc.startswith("Moral reasoning has a geometry")  # not the header line
    assert len(desc) <= seo.DESC_MAX and desc.endswith("…")
    chapter = head_of(site / "book" / "chapter-1-intro.html")
    cdesc = re.search(r'<meta name="description" content="([^"]*)">', chapter).group(1)
    assert cdesc.startswith("We write for the simplex")  # math and navigation skipped
    landing = head_of(site / "index.html")
    assert landing.count('name="description"') == 1  # its own description is kept
    assert f'<link rel="canonical" href="{BASE}/">' in landing


def test_a_wrapped_description_is_cleaned_for_the_preview_tags(site):
    seo.process(site, BASE)
    head = head_of(site / "wrapped.html")
    want = "Chapter 8: Stratification, from Geometric Ethics."
    assert f'<meta property="og:description" content="{want}">' in head
    assert head.count('name="description"') == 1  # the page's own tag is left as it is


def test_open_graph_and_image(site):
    seo.process(site, BASE)
    head = head_of(site / "encyclopedia" / "term.html")
    assert '<meta property="og:title" content="a term">' in head
    assert f'<meta property="og:url" content="{BASE}/encyclopedia/term.html">' in head
    assert "og:image" not in head  # no image file in this tree
    assert '<meta name="twitter:card" content="summary">' in head


def test_image_when_present(site):
    (site / "assets" / "og").mkdir(parents=True)
    (site / seo.OG_IMAGE).write_bytes(b"\x89PNG\r\n\x1a\n")
    seo.process(site, BASE)
    head = head_of(site / "book" / "index.html")
    assert f'<meta property="og:image" content="{BASE}/{seo.OG_IMAGE}">' in head
    assert '<meta name="twitter:card" content="summary_large_image">' in head


def test_structured_data(site):
    seo.process(site, BASE)
    (landing,) = ld_objects(site / "index.html")
    types = [g["@type"] for g in landing["@graph"]]
    assert types == ["WebSite", "BookSeries"]
    series = landing["@graph"][1]
    assert [b["url"] for b in series["hasPart"]] == [
        f"{BASE}/book/",
        f"{BASE}/geometric-law/",
    ]
    (book,) = ld_objects(site / "book" / "index.html")
    assert book["@type"] == "Book" and book["name"] == "Geometric Ethics"
    assert book["author"]["name"] == "Andrew H. Bond"
    (chapter,) = ld_objects(site / "book" / "chapter-1-intro.html")
    assert chapter["@type"] == "Chapter"
    assert chapter["isPartOf"] == {
        "@type": "Book",
        "name": "Geometric Ethics",
        "url": f"{BASE}/book/",
    }
    (notes,) = ld_objects(site / "geometric-law" / "notes.html")
    assert notes["@type"] == "WebPage"
    assert ld_objects(site / "encyclopedia" / "term.html") == []


def test_existing_tags_are_not_duplicated(site):
    seo.process(site, BASE)
    head = head_of(site / "own.html")
    assert head.count('rel="canonical"') == 1 and "https://example.org/own" in head
    assert head.count('property="og:title"') == 1 and 'content="Mine"' in head
    assert 'property="og:url"' in head  # the tags it lacked are still added


def test_bodies_unchanged_and_second_run_is_a_no_op(site):
    before = {
        p: body_of(p) for p in site.rglob("*.html") if "</head>" in p.read_text("utf-8")
    }
    first = seo.process(site, BASE)
    for p, body in before.items():
        assert body_of(p) == body, p
    snapshot = {
        p: p.read_text(encoding="utf-8") for p in site.rglob("*") if p.is_file()
    }
    second = seo.process(site, BASE)
    assert second["tagged"] == 0 and second["already"] == first["tagged"]
    for p, text in snapshot.items():
        assert p.read_text(encoding="utf-8") == text, p


def test_page_url_forms():
    assert seo.page_url(BASE, Path("index.html")) == f"{BASE}/"
    assert seo.page_url(BASE, Path("book/index.html")) == f"{BASE}/book/"
    assert seo.page_url(BASE, Path("a b/c.html")) == f"{BASE}/a%20b/c.html"
