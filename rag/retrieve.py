from __future__ import annotations
import os
from typing import List, Dict, Any
from dotenv import load_dotenv
import chromadb
from chromadb.utils import embedding_functions

def get_collection(persist_dir: str) -> chromadb.api.models.Collection.Collection:
    model = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
    client = chromadb.PersistentClient(path=persist_dir)
    embed_fn = embedding_functions.SentenceTransformerEmbeddingFunction(model_name=model)
    return client.get_or_create_collection(name="publications", embedding_function=embed_fn)

def retrieve(query: str, persist_dir: str, k: int = 5) -> Dict[str, Any]:
    coll = get_collection(persist_dir)
    res = coll.query(query_texts=[query], n_results=k, include=["documents","metadatas","distances"])
    # Normalize response
    out = []
    for i in range(len(res.get("documents", [[]])[0])):
        out.append({
            "text": res["documents"][0][i],
            "meta": res["metadatas"][0][i],
            "score": float(res["distances"][0][i]) if res.get("distances") else None,
        })
    return {"query": query, "results": out}
