#!/usr/bin/env python3
"""Clean Gutenberg texts and split into train/val/test JSONL chunks.
Usage: python3 scripts/clean_and_split.py --raw data/raw --out data --chunk 2000
Each line: {"id","book_id","title","author","source","license","text"}"""
import argparse, hashlib, json, os, random, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from catalog import BOOKS
META = {b[0]: b for b in BOOKS}

def clean(text):
    m = re.search(r"\*\*\* START OF (?:THE|THIS) PROJECT GUTENBERG.*?\*\*\*", text, re.S)
    if m: text = text[m.end():]
    m = re.search(r"\*\*\* END OF (?:THE|THIS) PROJECT GUTENBERG", text)
    if m: text = text[:m.start()]
    text = text.replace("\r\n", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

def chunks(text, size):
    paras, cur = text.split("\n\n"), ""
    for p in paras:
        if len(cur) + len(p) > size and cur: yield cur.strip(); cur = p
        else: cur = (cur + "\n\n" + p) if cur else p
    if cur.strip(): yield cur.strip()

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--raw", default="data/raw")
    ap.add_argument("--out", default="data"); ap.add_argument("--chunk", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=42); a = ap.parse_args()
    rows = []
    for fn in sorted(os.listdir(a.raw)):
        if not fn.endswith(".txt"): continue
        bid = int(fn[:-4]); _, title, author = META.get(bid, (bid, fn, "Unknown"))
        text = clean(open(os.path.join(a.raw, fn), encoding="utf-8", errors="replace").read())
        for i, ch in enumerate(chunks(text, a.chunk)):
            if len(ch) < 200: continue
            rows.append({"id": hashlib.sha1(f"{bid}-{i}".encode()).hexdigest()[:12],
                         "book_id": bid, "title": title, "author": author,
                         "source": f"https://www.gutenberg.org/ebooks/{bid}",
                         "license": "Public domain (Project Gutenberg; verify in your country)",
                         "text": ch})
    random.Random(a.seed).shuffle(rows)
    n = len(rows); splits = {"train": rows[:int(n*.9)], "validation": rows[int(n*.9):int(n*.95)], "test": rows[int(n*.95):]}
    os.makedirs(a.out, exist_ok=True)
    for name, part in splits.items():
        with open(os.path.join(a.out, f"{name}.jsonl"), "w", encoding="utf-8") as f:
            for r in part: f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(name, len(part))
    print("total chunks", n)

if __name__ == "__main__": main()
