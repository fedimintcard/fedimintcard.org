"""Sync the static header and footer on every page. Use --check to validate copies."""
import argparse
from pathlib import Path
import re

scripts = Path(__file__).resolve().parent
dist = scripts.parent / "dist"
links = [("/downloads", "Downloads"), ("/#buy", "Get cards"), ("/community", "Community"),
         ("/developers", "Developers"), ("/fund", "Fund"), ("/support", "Support")]
templates = (scripts / "navigation.html").read_text().strip().split("\n<!-- footer -->\n")


def nav_links(items):
    return " ".join(f'<a href="{href}">{label}</a>' for href, label in items)


def render(page, template):
    nav = template.replace("{{primary}}", nav_links(links)).replace("{{mobile}}", nav_links(links[1:]))
    href = "/" if page == "index" else f"/{page}"
    return nav.replace(f'href="{href}"', f'href="{href}" aria-current="page"')


def sync(path):
    html = path.read_text()
    for part, template in zip(("header", "footer"), templates):
        start, end = f"<!-- site {part} -->", f"<!-- end site {part} -->"
        if html.count(start) != 1 or html.count(end) != 1:
            raise ValueError(f"Expected one site {part} in {path.name}")
        html = re.sub(f"{start}.*?{end}", f"{start}\n{render(path.stem, template)}\n{end}", html, flags=re.S)
    return html


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for page in sorted(dist.glob("*.html")):
        result = sync(page)
        if result != page.read_text():
            if args.check:
                raise SystemExit(f"Navigation needs updating in {page.name}")
            page.write_text(result)
