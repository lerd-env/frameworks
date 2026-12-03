"""Render the README's framework logos from the store's own marks.

The marks under frameworks/ are monochrome by contract, which GitHub would
draw black and lose on a dark theme. This paints each one in its declared
colour on a white tile, so the README reads the same in either theme. A
framework sharing another's mark (Laravel for Rust, Laravel Go) gets its
runtime's mark as a corner badge, so the two tiles tell apart.

Run from the repo root after adding or changing a mark:
    python3 .github/scripts/readme_logos.py
"""

import json
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / ".github" / "logos"
RUNTIME_MARKS = pathlib.Path(__file__).resolve().parent / "runtime-marks"

TILE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">\
<rect x="0.5" y="0.5" width="63" height="63" rx="14" fill="#ffffff" stroke="#e4e4e7"/>\
<svg x="13" y="13" width="38" height="38" viewBox="{viewbox}" fill="{color}">{body}</svg>{badge}</svg>
"""

BADGE = """<circle cx="51" cy="51" r="11" fill="#ffffff" stroke="#e4e4e7"/>\
<svg x="43" y="43" width="16" height="16" viewBox="{viewbox}" fill="#18181b">{body}</svg>"""


def parse(mark: str) -> tuple[str, str]:
    root = re.match(r'\s*<svg[^>]*viewBox="([^"]+)"[^>]*>(.*)</svg>\s*$', mark, re.S)
    if not root:
        sys.exit("mark has no <svg viewBox=...> root")
    return root.group(1), root.group(2)


def render(mark: str, color: str, badge: str = "") -> str:
    viewbox, body = parse(mark)
    if badge:
        bviewbox, bbody = parse(badge)
        badge = BADGE.format(viewbox=bviewbox, body=bbody)
    return TILE.format(viewbox=viewbox, color=color, body=body, badge=badge)


def runtime_badge(name: str, definition: dict) -> str:
    runtime = (definition.get("dev_server") or {}).get("runtime", {}).get("name")
    mark = RUNTIME_MARKS / f"{runtime}.svg"
    if not runtime or not mark.exists():
        sys.exit(f"{name} shares another framework's mark, so it needs a runtime badge, and .github/scripts/runtime-marks/ has none for runtime {runtime!r}")
    return mark.read_text()


# One image of every tile, which lerd's own README embeds by URL so it lists
# the store without a commit of its own whenever a tile is added.
STRIP_COLUMNS = 17
CELL = 74  # a 64 tile plus the gap to the next


def strip(tiles: list[str]) -> str:
    # Variants drawing the same tile show once.
    tiles = list(dict.fromkeys(tiles))
    if not tiles:
        sys.exit("no tiles to put in .github/logos.svg")
    rows = [tiles[i:i + STRIP_COLUMNS] for i in range(0, len(tiles), STRIP_COLUMNS)]
    width = min(len(tiles), STRIP_COLUMNS) * CELL - 10
    height = len(rows) * CELL - 10
    out = []
    for r, row in enumerate(rows):
        left = (width - (len(row) * CELL - 10)) // 2
        for c, tile in enumerate(row):
            placed = f'<svg x="{left + c * CELL}" y="{r * CELL}" width="64" height="64" viewBox="0 0 64 64"'
            out.append(tile.strip().replace('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"', placed, 1))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">' + "".join(out) + "</svg>\n"


def main() -> None:
    index = json.loads((ROOT / "frameworks" / "index.json").read_text())
    OUT.mkdir(exist_ok=True)
    marks = [(ROOT / "frameworks" / f"{e['name']}.svg") for e in index["frameworks"]]
    texts = [m.read_text() for m in marks if m.exists()]
    tiles = []
    for entry in index["frameworks"]:
        name = entry["name"]
        mark = ROOT / "frameworks" / f"{name}.svg"
        if not mark.exists():
            sys.exit(f"{name} has no frameworks/{name}.svg, and the README table shows every framework's mark")
        definition = yaml.safe_load((ROOT / "frameworks" / name / f"{entry['latest']}.yaml").read_text())
        color = definition.get("color")
        if not color:
            sys.exit(f"{name}@{entry['latest']} declares no color:")
        text = mark.read_text()
        # Only a copy that runs on a dev server is badged, so the PHP original keeps a plain tile.
        badge = runtime_badge(name, definition) if texts.count(text) > 1 and definition.get("dev_server") else ""
        tiles.append(render(text, color, badge))
        (OUT / f"{name}.svg").write_text(tiles[-1])
        print(f"wrote .github/logos/{name}.svg")
    (ROOT / ".github" / "logos.svg").write_text(strip(tiles))
    print("wrote .github/logos.svg")


if __name__ == "__main__":
    main()
