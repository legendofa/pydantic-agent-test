class SimpleVectorDB:
    def __init__(self, dim: int):
        self.dim = dim
        # IndexFlatIP is not available in the faiss build, so use an L2 index here
        # (for normalized vectors, L2 distance ranking == cosine similarity ranking)
        self.index = faiss.IndexFlatL2(dim)
        self.metadata: List[Dict[str, Any]] = []

    def add(self, emb: np.ndarray, metadata: Dict[str, Any]):
        # emb: shape (dim,) or (1, dim)
        if emb.ndim == 1:
            emb = emb.reshape(1, -1)
        emb = emb.astype("float32")

        # Normalize to unit norm (length 1)
        norm = np.linalg.norm(emb, axis=1, keepdims=True)
        norm[norm == 0] = 1.0
        emb = emb / norm

        self.index.add(emb)
        self.metadata.append(metadata)

    def search(self, q_emb: np.ndarray, top_k: int = 5):
        # q_emb: shape (dim,) or (1, dim)
        if q_emb.ndim == 1:
            q = q_emb.reshape(1, -1)
        else:
            q = q_emb
        q = q.astype("float32")

        # Normalize similarly
        norm = np.linalg.norm(q, axis=1, keepdims=True)
        norm[norm == 0] = 1.0
        q = q / norm

        # L2 index returns "distance". Smaller is more similar.
        D, I = self.index.search(q, top_k)

        results = []
        for dist, idx in zip(D[0], I[0]):
            if idx < 0 or idx >= len(self.metadata):
                continue
            meta = dict(self.metadata[idx])

            # If you want to treat it like cosine similarity,
            # for unit vectors a,b: L2^2 = 2 - 2cos => cos = 1 - (L2^2)/2
            # The return D from faiss.IndexFlatL2 is L2^2 distance.
            # Here dist is the L2^2 value.
            cosine_sim = 1.0 - (float(dist) / 2.0)
            meta["_score"] = cosine_sim  # higher means more similar
            results.append(meta)

        return results
