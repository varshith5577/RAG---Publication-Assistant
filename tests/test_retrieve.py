from rag.retrieve import retrieve
from rag.ingest import build_index
import os

def test_retrieve_tmp(tmp_path):
    data = tmp_path / "mini.json"
    data.write_text('[{"id":"1","title":"A","publication_description":"alpha beta gamma"}]', encoding="utf-8")
    persist = tmp_path / ".vstore"
    build_index(str(data), str(persist))
    out = retrieve("alpha", str(persist), k=1)
    assert out["results"], "Should return at least one result"
