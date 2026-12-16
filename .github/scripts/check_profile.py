"""Offline checks for this profile and the generated contribution grid."""
from html.parser import HTMLParser
from pathlib import Path
import argparse
import re
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
GRID = ("github-contribution-grid-snake.svg", "github-contribution-grid-snake-dark.svg")
SVG = "{http://www.w3.org/2000/svg}"
REPO = "https://github.com/dkupratis-debug/dkupratis-debug"
NOTES = "https://dkupratis-debug.github.io/dave/"
GRID_ATTRIBUTES = {
    "svg": {"width", "height", "viewBox"},
    "rect": {"class", "x", "y", "width", "height", "rx", "ry"},
    "desc": set(),
    "style": set(),
}
ART = set("svg g style title desc rect circle path use defs linearGradient radialGradient "
          "stop ellipse clipPath text tspan pattern animate".split())
ANIMATED = {"width", "height", "x", "y", "opacity", "fill", "stroke", "transform", "cx", "cy", "r"}


def check_svg(path, *, generated=False):
    if path.is_symlink() or not path.is_file() or not 0 < path.stat().st_size <= 1_000_000:
        raise ValueError("expected a small, regular SVG file")
    source = path.read_text(encoding="utf-8")
    if re.search(r"<!(?!--)", source) or "<?" in source or "\0" in source:
        raise ValueError("unexpected XML declaration or directive")
    root = ET.fromstring(source)
    if root.tag != SVG + "svg":
        raise ValueError("expected an SVG root")
    ids = {node.get("id") for node in root.iter() if node.get("id")}
    for node in root.iter():
        name = node.tag.removeprefix(SVG)
        if not node.tag.startswith(SVG) or name not in (GRID_ATTRIBUTES if generated else ART):
            raise ValueError("unexpected SVG element")
        if generated and (set(node.attrib) - GRID_ATTRIBUTES[name] or
                          (node is not root and (node not in root or name == "svg"))):
            raise ValueError("unexpected contribution grid structure")
        for key, value in node.attrib.items():
            local = key.rsplit("}", 1)[-1].lower()
            if local.startswith("on") or local in {"src", "base"}:
                raise ValueError("unexpected active attribute")
            if local == "href" and (not value.startswith("#") or value[1:] not in ids):
                raise ValueError("reference must point inside this image")
            check_paint(value, ids)
        if name == "animate" and (node.get("attributeName") or "").lower() not in ANIMATED:
            raise ValueError("unexpected animated attribute")
        if name == "style":
            css = node.text or ""
            check_paint(re.sub(r"/\*.*?\*/", "", css, flags=re.S), ids)
            if generated:
                # The pinned generator uses only this small CSS vocabulary.
                if re.search(r"[^a-zA-Z0-9@#:.%;,{}()\s_-]", css) or re.search(r"@(?!keyframes\b)", css):
                    raise ValueError("unexpected contribution grid style")
                if set(re.findall(r"([\w-]+)\s*\(", css)) - {"translate", "scale", "var"}:
                    raise ValueError("unexpected contribution grid function")
    if generated and (root.find(SVG + "rect") is None or len(root.findall(SVG + "style")) != 1):
        raise ValueError("incomplete contribution grid")


def check_paint(value, ids):
    if re.search(r"\\|/\*|@import|javascript:|data:|https?:|//", value, re.I):
        raise ValueError("external or escaped resource")
    for match in re.finditer(r"url\s*\(", value, re.I):
        fragment = re.match(r"#([\w.-]+)\)", value[match.end():])
        if not fragment or fragment[1] not in ids:
            raise ValueError("paint must reference a local ID")


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src", "srcset"):
                if name == "srcset":
                    self.urls.extend(item.strip().split(" ")[0] for item in (value or "").split(","))
                else:
                    self.urls.append(value or "")


def check_link(url, headings):
    if not url or url.startswith("//") or "\\" in url or any(c.isspace() for c in url):
        raise ValueError("invalid profile link")
    ref = urlsplit(url)
    if ref.scheme or ref.netloc:
        if ref.scheme != "https" or not ref.hostname or ref.netloc != ref.hostname:
            raise ValueError("require plain HTTPS without embedded credentials or a port")
        return
    if not ref.path:
        if ref.fragment not in headings:
            raise ValueError("unknown README heading")
        return
    path = (ROOT / unquote(ref.path)).resolve()
    if not path.is_relative_to(ROOT) or not path.is_file():
        raise ValueError("missing or out-of-tree local file")


def check_profile():
    for path in (ROOT / "assets").rglob("*.svg"):
        check_svg(path)
    for page in ("README.md", "SECURITY.md"):
        text = (ROOT / page).read_text(encoding="utf-8")
        links = Links()
        links.feed(text)
        links.close()
        links.urls.extend(re.findall(r"\]\(([^)]*)\)", text))
        headings = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                    for h in re.findall(r"^#+ (.+)$", text, re.M)}
        for url in links.urls:
            check_link(url, headings)
        if page == "README.md" and (NOTES not in links.urls or NOTES + "feed.xml" not in links.urls
                                   or "**Follow**" not in text):
            raise ValueError("missing follow instructions, project notes or RSS")
        if page == "SECURITY.md" and REPO + "/security/advisories/new" not in links.urls:
            raise ValueError("missing private reporting link")


def check_grid(folder):
    if folder.is_symlink() or {entry.name for entry in folder.iterdir()} != set(GRID):
        raise ValueError("expected only the light and dark contribution grids")
    for name in GRID:
        check_svg(folder / name, generated=True)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--grid", type=Path)
    args = cli.parse_args()
    if args.grid:
        check_grid(args.grid)
        print("Both contribution grid files passed.")
    else:
        check_profile()
        print("Profile assets, links and reporting checks passed.")
