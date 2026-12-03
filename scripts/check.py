#!/usr/bin/env python3
"""Check the five published scenes, their links, and their share card offline."""

import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

PAGES_URL = "https://andydrewie.github.io/chocolate-and-fruits/"
COVER = "share/chocolate-and-fruits.jpg"
COLLECTION_TITLE = "Chocolate & Fruits"
# Fruit-picker label: Pages route, visible scene name, dry preview filename.
SCENES = {
    "Strawberry": ("", "Strawberries", "strawberries.jpg"),
    "Blueberry": ("blueberry/", "Blueberries", "blueberries.jpg"),
    "Pear": ("pear/", "Pears", "pears.jpg"),
    "Peeled banana": ("banana/", "Peeled Banana", "banana.jpg"),
    "Apple": ("apple/", "Apple", "apple.jpg"),
}


def srcset_urls(value):
    # A data: URL can contain a comma. Whitespace separates a URL from its descriptor.
    value = value.strip()
    while value:
        pattern = r"\S+" if value.startswith("data:") else r"[^,\s]+"
        match = re.match(pattern, value)
        if not match:
            value = value[1:].lstrip()
            continue
        candidate = match.group()
        yield candidate.rstrip(",")
        value = value[match.end():]
        if not candidate.endswith(","):
            _, _, value = value.partition(",")
        value = value.lstrip()


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.title = ""
        self.meta = {}
        self.links = []
        self.assets = []
        self.base = ""
        self.in_head = self.in_title = self.in_picker = False
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "head":
            self.in_head = True
        elif tag == "title" and self.in_head:
            self.in_title = True
        elif tag == "meta" and self.in_head:
            self.meta[a.get("property") or a.get("name")] = a.get("content", "")
        elif tag == "base" and self.in_head:
            self.base = a.get("href", "")
        elif tag == "nav":
            self.in_picker = a.get("id") == "fruit-picker"
        elif tag == "a" and self.in_picker:
            self.links.append((a.get("aria-label"), a.get("href", ""), a.get("aria-current")))
        if a.get("src"):
            self.assets.append(a["src"])
        if a.get("poster"):
            self.assets.append(a["poster"])
        if a.get("srcset"):
            self.assets.extend(srcset_urls(a["srcset"]))
        if tag == "link" and set(a.get("rel", "").split()) & {"stylesheet", "icon", "preload"}:
            self.assets.append(a.get("href", ""))

    def handle_data(self, text):
        if self.in_title:
            self.title += text

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "head":
            self.in_head = False
        elif tag == "nav":
            self.in_picker = False


def is_relative(url):
    parts = urlsplit(url)
    return bool(parts.path) and not (parts.scheme or parts.netloc or url.startswith("/"))


class ReadmeGallery(HTMLParser):
    """Read a card's image, visible text and destination from the same anchor."""

    def __init__(self, text):
        super().__init__()
        self.cards = []
        self.unlinked_images = []
        self.href = None
        self.text = []
        self.images = []
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a":
            self.href = a.get("href") or ""
            self.text = []
            self.images = []
        elif tag == "img":
            src = a.get("src") or ""
            if self.href is None:
                self.unlinked_images.append(src)
            else:
                self.images.append((src, (a.get("alt") or "").strip()))

    def handle_data(self, text):
        if self.href is not None:
            self.text.append(text)

    def handle_endtag(self, tag):
        if tag == "a" and self.href is not None:
            if self.images:
                label = " ".join("".join(self.text).split())
                self.cards.append((label, self.href, self.images))
            self.href = None


def check_readme(root, base):
    text = (root / "README.md").read_text(encoding="utf-8")
    gallery = ReadmeGallery(text)
    errors = []
    expected = {
        label: (urljoin(base, route), f"media/{filename}")
        for route, label, filename in SCENES.values()
    }
    seen = set()
    for label, href, images in gallery.cards:
        if label not in expected:
            errors.append(f"README.md: missing or unexpected visible fruit label {label!r} at {href!r}")
            continue
        if label in seen:
            errors.append(f"README.md: duplicate card for {label}")
        seen.add(label)
        target, path = expected[label]
        if href != target:
            errors.append(f"README.md: link {label} to {target}")
        if len(images) != 1 or images[0][0] != path:
            errors.append(f"README.md: use one dry preview at {path} for {label}")
        elif not images[0][1] or images[0][1].casefold() == label.casefold():
            errors.append(f"README.md: describe the {label} preview in its alt text")
        file = root / path
        if not file.is_file() or not file.stat().st_size:
            errors.append(f"README.md: missing or empty preview {path}")
    for label in sorted(expected.keys() - seen):
        errors.append(f"README.md: missing card for {label}")

    # A collection share card or old pour still outside the gallery would
    # reveal the result before a visitor chooses a fruit.
    markdown_images = re.findall(r"!\[[^\]]*\]\(\s*<?([^\s)>]+)", text)
    scene_dirs = (urljoin(base, "media/"), urljoin(base, "share/"))
    for src in gallery.unlinked_images + markdown_images:
        if urljoin(base, src).startswith(scene_dirs):
            errors.append(f"README.md: scene image {src!r} must appear in a labeled fruit card")
    return errors


def check(root, base):
    errors = []
    cover_url = urljoin(base, COVER)
    for label, (route, scene, _) in SCENES.items():
        file = root / route / "index.html"
        try:
            page = Page(file.read_text(encoding="utf-8"))
        except (OSError, UnicodeError) as exc:
            errors.append(str(exc))
            continue
        url = urljoin(base, route)
        page_base = urljoin(url, page.base)
        issues = []
        title = f"Chocolate & {scene}"
        if page.title.strip() != title:
            issues.append(f"expected <title>{title}</title>")
        expected = {
            "og:url": url, "og:image": cover_url, "twitter:image": cover_url,
            "og:title": COLLECTION_TITLE, "twitter:title": COLLECTION_TITLE,
        }
        if "twitter:url" in page.meta:
            expected["twitter:url"] = url
        for key, value in expected.items():
            if page.meta.get(key) != value:
                issues.append(f"{key} must be {value}")
        if sorted(name or "" for name, _, _ in page.links) != sorted(SCENES):
            issues.append("fruit picker must contain each of the five fruit links once")
        for name, href, current in page.links:
            if name not in SCENES:
                continue
            target = urljoin(base, SCENES[name][0])
            if not is_relative(href) or urljoin(page_base, href) not in (target, target + "index.html"):
                issues.append(f"{name} picker link {href!r} must resolve to {target}")
            if (current == "page") != (name == label):
                issues.append(f"incorrect aria-current on {name} picker link")
        for asset in page.assets:
            if asset.startswith("data:"):
                continue
            address = urlsplit(urljoin(page_base, asset))._replace(query="", fragment="").geturl()
            path = (root / unquote(address[len(base):])).resolve() if address.startswith(base) else None
            if not path or not path.is_relative_to(root) or not path.is_file() or not path.stat().st_size:
                issues.append(f"missing or outside-project asset {asset!r}")
        errors.extend(f"{file.relative_to(root)}: {issue}" for issue in issues)

    try:
        with (root / COVER).open("rb") as image:
            if image.read(3) != b"\xff\xd8\xff":
                errors.append(f"{COVER}: expected a JPEG image")
        errors.extend(check_readme(root, base))
    except (OSError, UnicodeError) as exc:
        errors.append(str(exc))
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--base-url", default=PAGES_URL, help="public HTTPS project URL")
    args = parser.parse_args()
    base_url = args.base_url.rstrip("/") + "/"
    if urlsplit(base_url).scheme != "https" or not urlsplit(base_url).netloc:
        parser.error("--base-url must be an absolute HTTPS URL")
    problems = check(args.root.resolve(), base_url)
    if problems:
        sys.exit("\n".join(problems))
    print("Verified scene titles, fruit links, page assets, share cards, and all five README fruit cards.")
