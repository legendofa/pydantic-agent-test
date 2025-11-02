def load_vdb(out_prefix: str) -> SimpleVectorDB:
    index_path = os.path.join(OUT_ROOT, f"{out_prefix}.index")
    meta_path = os.path.join(OUT_ROOT, f"{out_prefix}.jsonl")

    index = faiss.read_index(index_path)
    dim = index.d
    vdb = SimpleVectorDB(dim=dim)
    vdb.index = index

    metas = []
    with open(meta_path, "r", encoding="utf-8") as f:
        for line in f:
            metas.append(json.loads(line.strip()))
    vdb.metadata = metas

    return vdb