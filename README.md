---
license: cc0-1.0
language:
- en
task_categories:
- text-generation
- image-classification
pretty_name: Oumar Dataset — The Free Library for Training AI
size_categories:
- 1M<n<10M
tags:
- public-domain
- books
- images
- pretraining
- oumar-barry
---

# Oumar Dataset — The Free Library for Training AI

**You want to train your own AI? Start here. Come to us.**

Tons of free books. Tons of free images. One clean, legal, ready-to-train
dataset — built so anyone, anywhere, can train an AI without stealing
anyone's work and without paying anyone.

Created by **Oumar Barry, 15, New York, United States** — builder of
[Oty](https://oty-msg.vercel.app), Viral Vault and @Oum.x. Budget: $0.
Vision: the biggest free training library a teenager ever shipped.

## What's inside

| Part | Source | License | Target size |
|---|---|---|---|
| Classic books | Project Gutenberg | Public domain | 74 curated + 1,000s via Gutendex expansion |
| Images | Wikimedia Commons | Per-file PD / CC0 / CC BY / CC BY-SA | Unlimited categories |
| Images | Pexels | Pexels License | Unlimited (free API key) |
| Images | Openverse / NASA / Met Open Access | CC / public domain / CC0 | Unlimited |

Every text chunk and every image carries its own source and license
metadata. Nothing protected. Nothing scraped against the rules.

## Quick start

```bash
# 1. Download public-domain books (small test first)
python3 scripts/download_books.py --limit 5 --out data/raw

# 2. Clean + split into train / validation / test JSONL
python3 scripts/clean_and_split.py --raw data/raw --out data

# 3. Grow the catalog to 1,000+ books
python3 scripts/expand_catalog.py --pages 20

# 4. Download free images with license sidecars
python3 scripts/download_images.py --query "new york city night" --limit 50
```

## Load it for training

```python
from datasets import load_dataset

ds = load_dataset("json", data_files={
    "train": "data/train.jsonl",
    "validation": "data/validation.jsonl",
    "test": "data/test.jsonl",
})
print(ds["train"][0]["title"], ds["train"][0]["text"][:200])
```

Each row: `id, book_id, title, author, source, license, text`
(~2,000-character chunks, Gutenberg headers/footers stripped,
90/5/5 train/validation/test split, seed 42).

## Verified sample (already in this repo)

- 3 real public-domain books downloaded and processed:
  *Frankenstein* (Mary Shelley), *Pride and Prejudice* (Jane Austen),
  *Alice's Adventures in Wonderland* (Lewis Carroll)
- **753 training chunks** in `data/samples/` (677 train / 38 validation / 38 test)
- 4 real Wikimedia Commons images in `data/images/`, each with a
  `.json` license sidecar (CC BY 2.0)

## The curated catalog

74 hand-picked classics in `scripts/catalog.py`: Frankenstein, Dracula,
Sherlock Holmes, Moby Dick, Pride and Prejudice, Jane Eyre, War and Peace,
Crime and Punishment, The Odyssey, The Iliad, The Art of War, Meditations,
The Republic, Walden, The Souls of Black Folk, Narrative of Frederick
Douglass, and more — fiction, philosophy, science, history, poetry.
`expand_catalog.py` grows it to thousands through the Gutendex API,
keeping only `copyright=false` books with plain text.

## Licenses — read this, it's the whole point

- **Books**: public domain via Project Gutenberg. Public domain status
  can differ by country; verify for yours. The Gutenberg license terms
  apply if you use their trademark.
- **Images**: license is read **per file** and saved next to every image.
  Files without a stated license are refused by the script. CC BY means
  you must credit the artist (saved in the sidecar). CC BY-SA means
  share-alike. Pexels has its own license terms.
- **This package** (scripts, card, curation): CC0 / MIT — take it, build
  on it, train with it.

Honest warning: no dataset makes training a frontier AI free — compute
still costs money. What this kills is the data problem: legal, clean,
ready data at $0, forever. Fine-tune small open models, pretrain tiny
models, teach, experiment, ship.

## Roadmap

- [ ] 1,000-book release via Gutendex expansion
- [ ] Multilingual books (French first)
- [ ] Image captions (alt text) for vision-language training
- [ ] Instruction pairs generated from public-domain texts
- [ ] Parquet release + Hugging Face `load_dataset("oumar/oumar-dataset")`

## Author

**Oumar Barry** — 15 years old, New York, United States.
One repo at a time: Oty, Viral Vault, @Oum.x, OumAPI, Oumar OS, and now
the library everyone trains on.

*Your AI. Your data. Your rules.*
