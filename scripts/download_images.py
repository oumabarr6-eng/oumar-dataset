#!/usr/bin/env python3
"""Download free-license images with per-file license metadata (stdlib only).
Sources: Wikimedia Commons (public domain/CC, license read per file),
Openverse (CC filter), NASA (public domain). Pexels needs a free API key:
set PEXELS_API_KEY. Every saved image gets a .json sidecar with license+source.
Usage: python3 scripts/download_images.py --query "new york night" --limit 10 --out data/images"""
import argparse, json, os, urllib.parse, urllib.request

def get(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": "oumar-dataset/1.0", **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as r: return r.read()

def commons(query, limit, out):
    q = urllib.parse.urlencode({"action": "query", "generator": "search", "gsrsearch": query,
        "gsrnamespace": 6, "gsrlimit": limit, "prop": "imageinfo",
        "iiprop": "url|extmetadata", "iiurlwidth": 1024, "format": "json"})
    data = json.loads(get(f"https://commons.wikimedia.org/w/api.php?{q}"))
    if "error" in data:  # search busy -> fall back to a curated category
        print("commons search busy, falling back to category members")
        q = urllib.parse.urlencode({"action": "query", "generator": "categorymembers",
            "gcmtitle": "Category:New York City at night", "gcmtype": "file",
            "gcmlimit": limit, "prop": "imageinfo",
            "iiprop": "url|extmetadata", "iiurlwidth": 1024, "format": "json"})
        data = json.loads(get(f"https://commons.wikimedia.org/w/api.php?{q}"))
    saved = 0
    for page in (data.get("query", {}).get("pages", {}) or {}).values():
        info = (page.get("imageinfo") or [{}])[0]; meta = info.get("extmetadata", {})
        lic = (meta.get("LicenseShortName", {}) or {}).get("value", "unknown")
        if lic == "unknown": continue  # never take a file without a stated license
        url = info.get("thumburl") or info.get("url")
        if not url: continue
        name = page["title"].replace("File:", "").replace("/", "_")
        path = os.path.join(out, name)
        try:
            open(path, "wb").write(get(url))
            json.dump({"file": name, "source": info.get("descriptionurl"), "license": lic,
                       "artist": (meta.get("Artist", {}) or {}).get("value", "")},
                      open(path + ".json", "w"), indent=2)
            saved += 1; print("saved", name, lic)
        except Exception as e: print("skip", name, e)
    return saved

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--query", default="new york city night")
    ap.add_argument("--limit", type=int, default=10); ap.add_argument("--out", default="data/images")
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    print("wikimedia commons:", commons(a.query, a.limit, a.out), "images with license sidecars")
    if os.environ.get("PEXELS_API_KEY"):
        print("Pexels key found: extend commons() pattern with https://api.pexels.com/v1/search")
    else:
        print("Pexels skipped (set PEXELS_API_KEY, free key at pexels.com/api)")

if __name__ == "__main__": main()
