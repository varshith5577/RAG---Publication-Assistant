from __future__ import annotations
import os, json
import streamlit as st
from dotenv import load_dotenv
from rag.ingest import build_index
from rag.retrieve import retrieve
from rag.llm import generate_answer

load_dotenv()
st.set_page_config(page_title="Ready Tensor Publications RAG", page_icon="📄", layout="wide")

st.title("📄 Ready Tensor Publications RAG Assistant")

with st.sidebar:
    st.header("Settings")
    persist_dir = st.text_input("Vector store directory", value=".vectorstore")
    data_path = st.text_input("Dataset JSON path", value="data/project_1_publications.json")
    embedding_model = st.text_input("Embedding model", value=os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2"))
    if st.button("🔨 Build / Rebuild Index", type="primary"):
        with st.spinner("Building index..."):
            build_index(data_path=data_path, persist_dir=persist_dir, embedding_model=embedding_model)
        st.success("Index built! You can query now." )

st.markdown("Enter a question about the publications. The assistant uses retrieval over the dataset and optionally an LLM to synthesize an answer.")

q = st.text_input("Your question", value="What is this publication about?")
k = st.slider("Top-K passages", min_value=1, max_value=10, value=5)
if st.button("Ask"):
    with st.spinner("Retrieving..."):
        res = retrieve(q, persist_dir, k=k)
    st.subheader("🔎 Top Matches")
    for i, r in enumerate(res["results"], 1):
        with st.expander(f"Match #{i} — {r['meta'].get('title','(untitled)')}"):
            st.write(r["text"])
            st.caption(f"score: {r.get('score')}")
    with st.spinner("Generating answer..."):
        ans = generate_answer(q, res["results"])
    st.subheader("🧠 Answer")
    st.write(ans)
