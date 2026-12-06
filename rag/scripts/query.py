#!/usr/bin/env python3
"""Retrieve top-k chunks for a persona. Use the same --backend as build_index.py."""
import argparse, json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from build_index import ROOT, PERSONAS, embed  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--persona", required=True, choices=PERSONAS)
    ap.add_argument("--query", required=True)
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--backend", choices=["st", "hash"], default=None)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    idx = ROOT / a.persona / "index"
    if not (idx / "vectors.npy").exists():
        sys.exit(f"No index for '{a.persona}'. Add files to rag/{a.persona}/sources/ and run build_index.py.")
    meta = json.loads((idx / "meta.json").read_text())
    backend = a.backend or meta["backend"]
    vecs = np.load(idx / "vectors.npy")
    chunks = json.loads((idx / "chunks.json").read_text(encoding="utf-8"))
    q = embed([a.query], backend)[0]
    scores = vecs @ q
    top = np.argsort(-scores)[: a.k]
    hits = [{"title": chunks[i]["title"], "chunk": chunks[i]["n"], "score": round(float(scores[i]), 3),
             "text": chunks[i]["text"]} for i in top]
    if a.json:
        print(json.dumps(hits, ensure_ascii=False, indent=2))
    else:
        for h in hits:
            print(f"--- {h['title']} #{h['chunk']} (score {h['score']})\n{h['text']}\n")
        if not hits or hits[0]["score"] < 0.25:
            print("NOTE: weak hits - say 'evidence is thin'.")


if __name__ == "__main__":
    main()
