import os
import json
import faiss
import numpy as np
from typing import List, Dict, Any

OUT_ROOT = "./fashion_db"

class SimpleVectorDB:
    def __init__(self, dim: int):
        self.dim = dim
        self.index = faiss.IndexFlatL2(dim)
        self.metadata: List[Dict[str, Any]] = []

    def add(self, emb: np.ndarray, metadata: Dict[str, Any]):
        if emb.ndim == 1:
            emb = emb.reshape(1, -1)
        emb = emb.astype("float32")

        norm = np.linalg.norm(emb, axis=1, keepdims=True)
        norm[norm == 0] = 1.0
        emb = emb / norm

        self.index.add(emb)
        self.metadata.append(metadata)

    def search(self, q_emb: np.ndarray, top_k: int = 5):
        if q_emb.ndim == 1:
            q = q_emb.reshape(1, -1)
        else:
            q = q_emb
        q = q.astype("float32")

        norm = np.linalg.norm(q, axis=1, keepdims=True)
        norm[norm == 0] = 1.0
        q = q / norm

        D, I = self.index.search(q, top_k)

        results = []
        for dist, idx in zip(D[0], I[0]):
            if idx < 0 or idx >= len(self.metadata):
                continue
            meta = dict(self.metadata[idx])

            cosine_sim = 1.0 - (float(dist) / 2.0)
            meta["_score"] = cosine_sim
            results.append(meta)

        return results

def load_vdb(out_prefix: str) -> SimpleVectorDB:
    index_path = os.path.join(OUT_ROOT, f"{out_prefix}.index")
    meta_path = os.path.join(OUT_ROOT, f"{out_prefix}.jsonl")

    if os.path.exists(index_path) and os.path.getsize(index_path) > 0 and \
       os.path.exists(meta_path) and os.path.getsize(meta_path) > 0:
        index = faiss.read_index(index_path)
        dim = index.d
        vdb = SimpleVectorDB(dim=dim)
        vdb.index = index

        metas = []
        with open(meta_path, "r", encoding="utf-8") as f:
            for line in f:
                metas.append(json.loads(line.strip()))
        vdb.metadata = metas
    else:
        print(f"Warning: FAISS index or metadata not found or empty. Creating a dummy SimpleVectorDB.")
        # Create a dummy SimpleVectorDB with a default dimension (e.g., 128)
        vdb = SimpleVectorDB(dim=128)

    return vdb
