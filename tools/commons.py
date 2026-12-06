#!/usr/bin/env python3
"""Wikimedia Commons helper: fetch an image by file title, with author and license.

    python3 tools/commons.py search "<query>" [n]      -> list candidate files
    python3 tools/commons.py get <key> "<File:Title>"  -> img/<key>.jpg + entry in credits.json
"""
import json, time, re, subprocess, urllib.error, sys, urllib.parse, urllib.request, pathlib, html
HERE = pathlib.Path(__file__).resolve().parent.parent
API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "PortugalBookBuilder/1.0 (personal photo book)"}

def api(**p):
    p.update(format="json")
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(p), headers=UA)
    for i in range(6):
        try: return json.load(urllib.request.urlopen(req, timeout=30))
        except urllib.error.HTTPError as e:
            if e.code != 429 or i == 5: raise
            time.sleep(10 * (i + 1))

def clean(s):
    s = re.sub(r"<[^>]+>", "", s or ""); s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()

def info(title, width=1280):
    r = api(action="query", titles=title, prop="imageinfo", iiprop="url|extmetadata|size|mime", iiurlwidth=width)
    pg = next(iter(r["query"]["pages"].values()))
    if "imageinfo" not in pg: return None
    ii = pg["imageinfo"][0]; m = ii.get("extmetadata", {})
    g = lambda k: clean(m.get(k, {}).get("value", ""))
    return dict(title=pg["title"], page=ii["descriptionurl"], thumb=ii.get("thumburl") or ii["url"],
                w=ii["width"], h=ii["height"], author=g("Artist") or "Unknown", license=g("LicenseShortName"),
                license_url=g("LicenseUrl"), desc=g("ImageDescription")[:200])

def search(q, n=6):
    r = api(action="query", generator="search", gsrsearch=q, gsrnamespace=6, gsrlimit=n,
            prop="imageinfo", iiprop="size|mime")
    out = []
    for pg in sorted(r.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0)):
        ii = pg.get("imageinfo", [{}])[0]
        if ii.get("mime", "").startswith("image/") and "svg" not in ii.get("mime", ""):
            out.append((pg["title"], ii.get("width"), ii.get("height")))
    return out

def fetch(url, dest):
    for i in range(6):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read(); break
        except urllib.error.HTTPError as e:
            if e.code != 429 or i == 5: raise
            time.sleep(8 * (i + 1))
    tmp = dest.with_suffix(".dl")
    tmp.write_bytes(data)
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "78", "-Z", "1800", str(tmp), "--out", str(dest)], capture_output=True, check=True)
    tmp.unlink()

def get(key, title):
    d = info(title)
    if not d: sys.exit(f"not found: {title}")
    fetch(d["thumb"].split("?")[0].replace("thumb.wikimedia.org","upload.wikimedia.org"), HERE / "img" / f"{key}.jpg")
    cf = HERE / "credits.json"
    cr = json.loads(cf.read_text()) if cf.exists() else {}
    cr[key] = d; cf.write_text(json.dumps(cr, indent=1, ensure_ascii=False))
    print(f"{key}: {d['title']} | {d['author']} | {d['license']}")

if __name__ == "__main__":
    if sys.argv[1] == "search":
        for t in search(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 6): print(t)
    elif sys.argv[1] == "get": get(sys.argv[2], sys.argv[3])
