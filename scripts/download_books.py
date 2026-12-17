#!/usr/bin/env python3
"""Download public-domain books from Project Gutenberg (stdlib only).
Usage: python3 scripts/download_books.py --limit 5 --out data/raw
Verifies the Gutenberg header before saving. Respect Gutenberg's robot
policy: default delay 2s between requests, small batches."""
import argparse, os, sys, time, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from catalog import BOOKS

def fetch(book_id):
    for url in (f"https://www.gutenberg.org/files/{book_id}/{book_id}-0.txt",
                f"https://www.gutenberg.org/files/{book_id}/{book_id}.txt",
                f"https://www.gutenberg.org/cache/epub/{book_id}/pg{book_id}.txt"):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "oumar-dataset/1.0 (public domain research)"})
            with urllib.request.urlopen(req, timeout=30) as r:
                text = r.read().decode("utf-8", "replace")
            if "PROJECT GUTENBERG" in text[:4000].upper():
                return text, url
        except Exception as e:
            print(f"  {url} -> {e}")
    return None, None

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--limit", type=int, default=5)
    ap.add_argument("--out", default="data/raw"); ap.add_argument("--delay", type=float, default=2.0)
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True); ok = 0
    for book_id, title, author in BOOKS[:a.limit]:
        path = os.path.join(a.out, f"{book_id}.txt")
        if os.path.exists(path): print(f"skip {book_id} {title}"); ok += 1; continue
        print(f"downloading {book_id} {title} — {author}")
        text, url = fetch(book_id)
        if text:
            open(path, "w", encoding="utf-8").write(text); ok += 1
            print(f"  saved {len(text)} chars from {url}")
        else: print("  FAILED, skipped")
        time.sleep(a.delay)
    print(f"done: {ok}/{min(a.limit,len(BOOKS))} books in {a.out}")

if __name__ == "__main__": main()
