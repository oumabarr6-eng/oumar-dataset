# Publish on Hugging Face (5 minutes, free)

1. Create a free account at https://huggingface.co/join
2. New Dataset: https://huggingface.co/new-dataset
   - Name: `oumar-dataset` — License: CC0 — Public
3. Upload: README.md (the dataset card), data/samples/*.jsonl,
   scripts/, docs/. Or push with git:
   ```bash
   pip install huggingface_hub
   huggingface-cli login
   huggingface-cli upload <username>/oumar-dataset . --repo-type dataset
   ```
4. For the big release: run expand_catalog.py + download_books.py
   --limit 1000 (respect the 2s delay), clean_and_split.py, convert
   JSONL to Parquet, upload. Git LFS handles large files.
5. Share the link everywhere: GitHub profile, Oty, Viral Vault, @Oum.x.
