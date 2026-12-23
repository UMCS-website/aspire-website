"""Build the public Pages tree from production and preview checkouts."""
from html.parser import HTMLParser
from pathlib import Path
from shutil import copyfile
from sys import argv
from urllib.parse import urlsplit

BASE = "https://umcs-website.github.io/aspire-website/"
PAGES = ("index.html", "research.html", "publications.html", "members.html")
STATIC = {"styles.css", "script.js", "favicon.svg", "images/og_image.png"}
BANNER = """<div lang="en" style="background:#003366;color:white;padding:.5rem;text-align:center;font-weight:600">
        Preview <span lang="ja">／ プレビュー</span>
    </div>"""


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.ids = set()
        self.links = []
        self.meta = {}
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "meta" and "property" in attrs:
            self.meta[attrs["property"]] = attrs["content"]
        if attrs.get("rel") == "canonical":
            self.meta["canonical"] = attrs["href"]
        for key in ("href", "src", "poster"):
            if key in attrs:
                self.links.append(urlsplit(attrs[key]))


def preview_html(html, name):
    if html.count("<title>") != 1 or html.count("<body>") != 1:
        raise ValueError(f"Cannot mark preview in {name}")
    html = html.replace("<title>", '<meta name="robots" content="noindex, nofollow">\n    <title>[Preview] ')
    html = html.replace("<body>", "<body>\n    " + BANNER)
    for prop in ("og:url", "og:image"):
        start = f'property="{prop}" content="{BASE}'
        html = html.replace(start, start + "preview/")
    return html


def build(source, output, preview):
    output.mkdir(parents=True, exist_ok=False)
    assets = STATIC.copy()
    pages = {}
    for name in PAGES:
        if (source / name).is_symlink():
            raise ValueError(f"Symlink not allowed: {name}")
        html = (source / name).read_text(encoding="utf-8")
        url = BASE + ("" if name == "index.html" else name)
        if preview:
            html = preview_html(html, name)
        page = pages[name] = Page(html)
        prefix = BASE + ("preview/" if preview else "")
        if (page.meta.get("canonical") != url or
                page.meta.get("og:url") != prefix + url.removeprefix(BASE) or
                page.meta.get("og:image") != prefix + "images/og_image.png"):
            raise ValueError(f"Check canonical and social metadata in {name}")
        (output / name).write_text(html, encoding="utf-8")

    for name, page in pages.items():
        for link in page.links:
            if link.scheme in ("http", "https", "mailto", "tel"):
                continue
            target = link.path or name
            path = Path(target)
            if link.netloc or link.scheme or any(p.startswith(".") for p in path.parts):
                raise ValueError(f"Invalid local link in {name}: {link}")
            if target in pages:
                if link.fragment and link.fragment not in pages[target].ids:
                    raise ValueError(f"Missing anchor in {target}: {link.fragment}")
            elif target.startswith("images/") and path.suffix.lower() in {
                    ".png", ".jpg", ".jpeg", ".webp", ".mp4", ".gif", ".avif"}:
                assets.add(target)
            elif target not in STATIC:
                raise ValueError(f"Unexpected file in {name}: {target}")

    for asset in sorted(assets):
        file = source / asset
        if file.resolve(strict=True) != source.resolve() / asset:
            raise ValueError(f"Symlink not allowed: {file}")
        (output / asset).parent.mkdir(parents=True, exist_ok=True)
        copyfile(file, output / asset)
    print(f"{output}: {len(pages)} pages, {len(assets)} assets")


if __name__ == "__main__":
    main, preview, out = map(Path, argv[1:])
    build(main, out, False)
    build(preview, out / "preview", True)
