from __future__ import annotations
import argparse, json, os, uuid
from typing import List, Dict, Any
from dotenv import load_dotenv
import chromadb
from chromadb.utils import embedding_functions
from rag.utils import clean_text, to_chunks

def load_items(path: str) -> List[Dict[str, Any]]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    assert isinstance(data, list), "Dataset must be a list of items"
    return data

def build_index(data_path: str, persist_dir: str, embedding_model: str = None) -> None:
    os.makedirs(persist_dir, exist_ok=True)
    client = chromadb.PersistentClient(path=persist_dir)
    model = embedding_model or os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
    embed_fn = embedding_functions.SentenceTransformerEmbeddingFunction(model_name=model)
    coll = client.get_or_create_collection(name="publications", embedding_function=embed_fn)

    items = load_items(data_path)
    docs, ids, metas = [], [], []
    for it in items:
        pid = str(it.get("id") or uuid.uuid4())
        title = clean_text(it.get("title", ""))
        desc = clean_text(it.get("publication_description", ""))
        merged = (title + "\n\n" + desc).strip()
        if not merged:
            continue
        # Chunk, but most entries will be short
        chunks = to_chunks(merged, max_tokens=300)
        for i, ch in enumerate(chunks):
            ids.append(f"{pid}:{i}")
            docs.append(ch)
            metas.append({"source_id": pid, "title": title})

    if not docs:
        raise RuntimeError("No documents to index.")
    coll.add(documents=docs, metadatas=metas, ids=ids)
    print(f"Indexed {len(docs)} chunks from {len(items)} items into {persist_dir}")

if __name__ == "__main__":
    load_dotenv()
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True, help="Path to publications JSON file")
    ap.add_argument("--persist_dir", default="./.vectorstore", help="Chroma persist dir")
    ap.add_argument("--embedding_model", default=None, help="SentenceTransformers model name")
    args = ap.parse_args()
    build_index(args.data, args.persist_dir, args.embedding_model)
