# rag/ — your own sources, kept local

This template ships **no books, filings, or index files**. Bring your own,
legally obtained material, and keep it on your machine. `rag/*/sources/` and
`rag/*/index/` are git-ignored so you don't publish them by accident.

Respect the copyright of what you index: use it for private study, never
commit it, and make personas paraphrase and cite instead of quoting at length.

## Layout
```
rag/
  README.md
  scripts/
    build_index.py       # chunk + embed + save
    query.py             # retrieve top-k chunks for a persona
  buffett/sources/       # your .txt / .md files (convert PDFs/EPUBs to text first)
  lynch/sources/
  marks/sources/
  graham/sources/
  moderator/sources/     # optional: methodology papers, your own checklists
  evidence/sources/      # optional: filings and releases you want checked against
```
Indexes are written to `rag/<persona>/index/` (ignored by git).

## Index
```bash
pip install numpy sentence-transformers          # embeddings (local, CPU is fine)
python rag/scripts/build_index.py --persona buffett
python rag/scripts/build_index.py --all
```
No network or model download? Use the dependency-free fallback to try the flow:
```bash
python rag/scripts/build_index.py --persona buffett --backend hash
```
(`hash` is a crude bag-of-words embedding. Fine for smoke tests, weak for real use.)

## Query
```bash
python rag/scripts/query.py --persona buffett --query "what protects margins over a decade" --k 5
python rag/scripts/query.py --persona buffett --query "..." --json
```
Use the same `--backend` you built with.

## Using it from a bot
Bots on Grok Bot can run shell commands on your box, so the persona's
instruction "retrieve before answering" can be backed by the command above.
Rules every persona follows:
1. Retrieve first; cite the source title.
2. If hits are weak, say "evidence is thin".
3. Never reproduce long passages; paraphrase.
4. Never invent quotes.

## Tips
- Convert books to `.txt` (e.g. `pdftotext`) and name files by title: the title is what gets cited.
- Chunk size is ~2,000 characters with overlap; edit `--chunk` / `--overlap`.
- Keep the evidence officer's corpus separate: primary documents only (filings, releases).
- Re-run `build_index.py` after adding files.
