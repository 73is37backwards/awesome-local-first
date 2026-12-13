"""Generate a complete, versioned offline snapshot from Astro's output."""
import hashlib
import json
import struct
import zlib
from pathlib import Path
from urllib.parse import quote
from xml.etree.ElementTree import Element, SubElement, ElementTree

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
BASE = "/awesome-local-first/"

def icon(size):
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))
    pixels = bytearray()
    for y in range(size):
        pixels.append(0)
        for x in range(size):
            d = (abs(x - size / 2) + abs(y - size / 2)) / size
            pixels.extend((132, 229, 174) if 0.30 < d < 0.36 or d < 0.15 else (20, 43, 32))
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(pixels)) + chunk(b"IEND", b"")

def build():
    if not (DIST / "index.html").is_file():
        raise RuntimeError("Run Astro build first")
    for n in (192, 512):
        (DIST / f"icon-{n}.png").write_bytes(icon(n))
    manifest = dict(name="Awesome Local-First", short_name="Local-First", id=BASE, start_url=BASE, scope=BASE,
                    display="standalone", background_color="#101613", theme_color="#101613",
                    icons=[dict(src=f"{BASE}icon-{n}.png", sizes=f"{n}x{n}", type="image/png", purpose="any") for n in (192, 512)])
    (DIST / "manifest.webmanifest").write_text(json.dumps(manifest), encoding="utf-8")
    (DIST / "offline.html").write_text(
        '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        '<title>Offline / Нет сети</title><body><main><h1>Page unavailable offline / Страница недоступна офлайн</h1>'
        f'<p><a href="{BASE}">Open cached catalogue / Открыть каталог</a></p></main></body></html>', encoding="utf-8")
    sitemap = Element('urlset', xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
    for page in sorted(DIST.rglob('index.html')):
        rel = page.relative_to(DIST).parent.as_posix()
        if rel in {'collections', 'compare'}:
            continue
        route = BASE if rel == '.' else BASE + quote(rel, safe='/') + '/'
        SubElement(SubElement(sitemap, 'url'), 'loc').text = 'https://onmaynec.github.io' + route
    ElementTree(sitemap).write(DIST / 'sitemap.xml', encoding='utf-8', xml_declaration=True)
    routes = {}
    for p in sorted(DIST.rglob("*")):
        if not p.is_file() or p.name in {"sw.js", "precache.json"}:
            continue
        path = BASE + quote(p.relative_to(DIST).as_posix(), safe="/")
        url = path[:-len("index.html")] if path.endswith("/index.html") else path
        routes[url] = hashlib.sha256(p.read_bytes()).hexdigest()
    template = (ROOT / "sw.template.js").read_text(encoding="utf-8")
    version = hashlib.sha256((json.dumps(routes, sort_keys=True) + template).encode()).hexdigest()[:20]
    (DIST / "precache.json").write_text(json.dumps(dict(version=version, urls=routes)), encoding="utf-8")
    (DIST / "sw.js").write_text(template.replace("__VERSION__", version).replace("__ROUTES__", json.dumps(routes)), encoding="utf-8")
    print(f"Generated offline snapshot {version} with {len(routes)} resources")

if __name__ == "__main__":
    build()
