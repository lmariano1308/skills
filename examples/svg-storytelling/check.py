"""Offline structural checks only. No JS execution, layout or interaction testing.

The URL checks cover the literal resource syntax used by this document.
They are not a sandbox for arbitrary HTML, CSS or JavaScript.
"""
import json
import re
from html.parser import HTMLParser
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = {}
        self.stack = []
        self.links = []
        self.data = []
        self.code = []

    def handle_starttag(self, tag, attrs):
        require(tag not in "base link iframe object embed".split(), f"unexpected {tag}")
        fields = dict(attrs)
        name = fields.get("id")
        if name:
            require(name not in self.ids, f"duplicate id {name}")
            self.ids[name] = (tag, fields, self.stack.copy())
        for key, value in attrs:
            if key in ("href", "xlink:href", "src", "srcset", "poster", "action", "data"):
                self.links.append(value or "")
        if tag not in ("meta", "input", "br"):
            self.stack.append((tag, name))

    def handle_endtag(self, tag):
        require(self.stack and self.stack[-1][0] == tag, f"unmatched closing {tag}")
        self.stack.pop()

    def handle_data(self, data):
        if self.stack and self.stack[-1][0] == "script":
            (self.data if self.stack[-1][1] == "frames" else self.code).append(data)


def check(source):
    doc = Document()
    doc.feed(source)
    doc.close()
    require(not doc.stack, f"unclosed elements {doc.stack}")
    for tag, names in {
        "svg": "line", "g": "rail printer scanner press ticket seal ram rollers wheel",
        "path": "beam repair signal", "button": "play reset", "input": "progress",
        "strong": "state", "p": "note", "output": "percent", "script": "frames",
    }.items():
        for name in names.split():
            require(name in doc.ids and doc.ids[name][0] == tag, f"missing {tag} #{name}")
            parents = doc.ids[name][2]
            if tag in ("g", "path"):
                require(("svg", "line") in parents, f"#{name} outside drawing")
            if name in ("seal", "repair"):
                require(("g", "ticket") in parents, f"#{name} must travel with ticket")
    slider = doc.ids["progress"][1]
    require(all(slider.get(k) == v for k, v in
                dict(type="range", min="0", max="100").items()), "expected range 0..100")
    require(not re.search(r"(?i)https?:|//|@import|\b(fetch|import|XMLHttpRequest|WebSocket)\b", source),
            "external URL or network construct")
    doc.links.extend(s.strip(" \"'") for s in re.findall(r"url\s*\(([^)]*)\)", source, re.I))
    for link in doc.links:
        require(link.startswith("#") and link[1:] in doc.ids, "invalid or external resource reference")
    code = "".join(doc.code)
    require("JSON.parse($('frames').textContent)" in code, "missing shared frame reader")
    require(doc.ids["frames"][1].get("type") == "application/json", "expected JSON frames")
    frames = json.loads("".join(doc.data))
    # Coordinates correspond to station centers in the SVG viewBox.
    route = [160, 160, 500, 500, 500, 160, 160, 500, 500, 790, 790, 790]
    states = "Print Feed Scan Rejected Return Reprint Retry Rescan Passed Stamp Sealed Complete".split()
    require(isinstance(frames, list) and len(frames) == len(route), "incomplete inspection route")
    previous = -1
    for row, expected, label in zip(frames, route, states):
        require(isinstance(row, list) and len(row) == 4, f"invalid frame for {label}")
        time, x, state, note = row
        require(type(time) is int and previous < time <= 100, f"invalid progress at {label}")
        require(x == expected and state == label, f"expected {label} at x={expected}")
        require(isinstance(note, str) and note.strip(), f"missing explanation for {label}")
        previous = time
    require(frames[0][0] == 0 and previous == 100, "route must span 0..100")


if __name__ == "__main__":
    try:
        check(Path(__file__).with_name("index.html").read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise SystemExit(f"SVG inspection failed — {error}") from None
    print("SVG structure, local references and inspection route passed.")
