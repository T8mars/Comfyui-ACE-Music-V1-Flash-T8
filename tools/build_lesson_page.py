"""Rebuild the offline lesson page in a fully extracted 14-lesson pack."""

from __future__ import annotations

import argparse
from base64 import b64encode
from html.parser import HTMLParser
import json
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / "tutorials" / "offline" / "template.html"
MARKER = '<script type="application/json" id="files">{}</script>'


class Downloads(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a" and "download" in attrs:
            path = Path(attrs["href"])
            if self.paths.setdefault(path.name, path) != path:
                raise ValueError(f"Duplicate download name: {path.name}")


def render(folder: Path) -> str:
    template = TEMPLATE.read_text(encoding="utf-8")
    if template.count(MARKER) != 1:
        raise ValueError("Expected one empty download manifest")
    links = Downloads()
    links.feed(template)
    links.close()
    files = {}
    for name, path in links.paths.items():
        source = (folder / path).resolve()
        if not source.is_relative_to(folder.resolve()):
            raise ValueError(f"Download outside lesson folder: {name}")
        files[name] = b64encode(source.read_bytes()).decode("ascii")
    manifest = json.dumps(files, ensure_ascii=False).replace("<", r"\u003c")
    return template.replace(MARKER, MARKER.replace("{}", manifest))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Folder containing 工作流 and 成品")
    folder = parser.parse_args().folder
    page = render(folder)
    target = folder / "教学目录.html"
    target.write_text(page, encoding="utf-8", newline="\n")
    print(target)
