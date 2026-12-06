#!/usr/bin/env python3
"""Build a small local vector index for one persona's sources.

Reads  rag/<persona>/sources/*.{txt,md}
Writes rag/<persona>/index/{vectors.npy,chunks.json,meta.json}

Backends:
  st    sentence-transformers (default; pip install sentence-transformers numpy)
  hash  dependency-free hashed bag-of-words (smoke tests only)
"""
import argparse, hashlib, json, re, sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PERSONAS = ["buffett", "lynch", "marks", "graham", "moderator", "evidence"]
ST_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
HASH_DIM = 512


def embed(texts, backend):
    if backend == "hash":
        out = np.zeros((len(texts), HASH_DIM), dtype="float32")
        for i, t in enumerate(texts):
            for w in re.findall(r"\w+", t.lower()):
                h = int(hashlib.md5(w.encode()).hexdigest(), 16)
                out[i, h % HASH_DIM] += 1.0
        vecs = out
    else:
        from sentence_transformers import SentenceTransformer
        vecs = SentenceTransformer(ST_MODEL).encode(texts, show_progress_bar=True)
        vecs = np.asarray(vecs, dtype="float32")
    norms = np.linalg.norm(vecs, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    return vecs / norms


def chunk(text, size, overlap):
    text = re.sub(r"\s+", " ", text).strip()
    step = max(1, size - overlap)
    return [text[i:i + size] for i in range(0, len(text), step) if text[i:i + size].strip()]


def build(persona, backend, size, overlap):
    src = ROOT / persona / "sources"
    files = sorted(p for p in src.glob("*") if p.suffix.lower() in {".txt", ".md"}) if src.exists() else []
    if not files:
        print(f"[{persona}] no .txt/.md files in {src.relative_to(ROOT.parent)} - skipped")
        return
    chunks = []
    for f in files:
        for n, c in enumerate(chunk(f.read_text(encoding="utf-8", errors="ignore"), size, overlap)):
            chunks.append({"title": f.stem, "n": n, "text": c})
    vecs = embed([c["text"] for c in chunks], backend)
    out = ROOT / persona / "index"
    out.mkdir(parents=True, exist_ok=True)
    np.save(out / "vectors.npy", vecs)
    (out / "chunks.json").write_text(json.dumps(chunks, ensure_ascii=False), encoding="utf-8")
    (out / "meta.json").write_text(json.dumps({"backend": backend, "chunks": len(chunks), "files": len(files)}))
    print(f"[{persona}] {len(files)} files -> {len(chunks)} chunks ({backend})")


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--persona", choices=PERSONAS)
    g.add_argument("--all", action="store_true")
    ap.add_argument("--backend", choices=["st", "hash"], default="st")
    ap.add_argument("--chunk", type=int, default=2000)
    ap.add_argument("--overlap", type=int, default=300)
    a = ap.parse_args()
    for p in (PERSONAS if a.all else [a.persona]):
        build(p, a.backend, a.chunk, a.overlap)


if __name__ == "__main__":
    sys.exit(main())
