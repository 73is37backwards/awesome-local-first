"""Smoke-test that the generated static catalogue includes every real entry."""
import json
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT.parent / "data/entries.json").read_text(encoding="utf-8"))

class Catalogue(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.scripts = []
        self.modules = 0
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "article" and "data-entry" in attrs:
            self.ids.append(attrs["data-entry"])
        if tag == "script" and attrs.get("type") == "module":
            self.modules += 1
            if "src" in attrs:
                self.scripts.append(attrs["src"])

parser = Catalogue()
parser.feed((ROOT / "dist/index.html").read_text(encoding="utf-8"))
assert sorted(parser.ids) == sorted(e["id"] for e in data["entries"]), "Missing or duplicate catalogue entries"
assert parser.modules, "Client module missing"
for src in parser.scripts:
    assert src.startswith("/awesome-local-first/"), f"Incorrect asset base: {src}"
    assert (ROOT / "dist" / src.removeprefix("/awesome-local-first/")).is_file(), f"Missing asset: {src}"
assert (ROOT / "dist/favicon.svg").is_file()
print(f"Verified {len(parser.ids)} generated entries and local assets")

for entry in data["entries"]:
    page = ROOT / "dist/projects" / entry["id"] / "index.html"
    assert page.is_file(), f"Missing detail page: {entry['id']}"
    assert entry["name"] in page.read_text(encoding="utf-8") or "&" in entry["name"], entry["id"]
assert (ROOT / "dist/compare/index.html").is_file(), "Comparison page missing"
print("Verified all static detail routes and comparison route")

import hashlib
from urllib.parse import unquote
inventory = json.loads((ROOT / "dist/precache.json").read_text(encoding="utf-8"))
base = "/awesome-local-first/"
assert base in inventory["urls"]
for entry in data["entries"]:
    assert base + "projects/" + entry["id"] + "/" in inventory["urls"]
for route in ("compare/", "collections/", "offline.html", "manifest.webmanifest", "icon-192.png", "icon-512.png"):
    assert base + route in inventory["urls"], route
for url, digest in inventory["urls"].items():
    assert url.startswith(base)
    rel = unquote(url[len(base):])
    path = ROOT / "dist" / (rel + "index.html" if not rel or rel.endswith("/") else rel)
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, url
manifest = json.loads((ROOT / "dist/manifest.webmanifest").read_text(encoding="utf-8"))
assert manifest["scope"] == manifest["start_url"] == base
assert inventory["version"] in (ROOT / "dist/sw.js").read_text(encoding="utf-8")
print("Verified PWA cache inventory and manifest")

from xml.etree import ElementTree
assert (ROOT / "dist/categories/index.html").is_file()
assert base + "categories/" in inventory["urls"]
for category in data["categories"]:
    rel = "categories/" + category["id"] + "/"
    assert (ROOT / "dist" / rel / "index.html").is_file(), rel
    assert base + rel in inventory["urls"], rel
ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
locations = {e.text for e in ElementTree.parse(ROOT / "dist/sitemap.xml").findall("s:url/s:loc", ns)}
expected = {"https://onmaynec.github.io" + base, "https://onmaynec.github.io" + base + "categories/"}
expected.update("https://onmaynec.github.io" + base + "projects/" + e["id"] + "/" for e in data["entries"])
expected.update("https://onmaynec.github.io" + base + "categories/" + c["id"] + "/" for c in data["categories"])
assert locations == expected, "Sitemap must contain exactly public catalogue routes"
assert base + "sitemap.xml" in inventory["urls"]
print("Verified category routes, public sitemap and offline inventory")
