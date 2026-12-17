#!/usr/bin/env python3
"""Grow the catalog to 1,000+ books via the Gutendex API (Project Gutenberg
metadata). Usage: python3 scripts/expand_catalog.py --pages 20
Writes data/catalog_expanded.json. Only books with a plain-text format and
copyright=false (public domain in the US) are kept."""
import argparse, json, os, urllib.request

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--pages", type=int, default=20)
    a = ap.parse_args(); books, url = [], "https://gutendex.com/books/?copyright=false&languages=en"
    for _ in range(a.pages):
        if not url: break
        req = urllib.request.Request(url, headers={"User-Agent": "oumar-dataset/1.0"})
        with urllib.request.urlopen(req, timeout=60) as r: data = json.loads(r.read())
        for b in data.get("results", []):
            if any("text/plain" in k for k in b.get("formats", {})):
                books.append({"id": b["id"], "title": b["title"],
                              "authors": [x["name"] for x in b.get("authors", [])],
                              "downloads": b.get("download_count", 0)})
        url = data.get("next"); print(len(books), "books so far")
    os.makedirs("data", exist_ok=True)
    json.dump(books, open("data/catalog_expanded.json", "w"), indent=2)
    print("saved", len(books), "public-domain books to data/catalog_expanded.json")

if __name__ == "__main__": main()
