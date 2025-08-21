# 📄 Ready Tensor Publications RAG Assistant  

A Retrieval-Augmented Generation (RAG) assistant that answers natural language questions about a small set of **Ready Tensor publications**.  
It allows readers to explore what each publication is about, what tools or models were used, and any limitations or assumptions.  

---

## ✨ Features  
- 🔍 **Semantic search** over 20–50 Ready Tensor publications.  
- 🧠 **Embeddings** powered by [SentenceTransformers](https://www.sbert.net/) (`all-MiniLM-L6-v2`).  
- 📦 **Vector database** using [ChromaDB](https://www.trychroma.com/).  
- 🤖 **Answer synthesis** with OpenAI GPT models (optional).  
- 💻 **Interactive UI** built with [Streamlit](https://streamlit.io/).  
- 🛠️ **Fallback mode** (no API key required) → shows extractive answers with citations.  
- ✅ Includes tests, sample Q&A, and clean repo structure.  

---

## 🏗️ Project Architecture  

```
         User Question
               │
       (Embed with SBERT)
               │
               ▼
          [ChromaDB]
     ┌─────────────────┐
     │ Retrieve Top-K  │
     └─────────────────┘
               │
     ┌─────────┴──────────┐
     │                    │
(OpenAI GPT synthesis)    │
 (if API key)             │
     │                    │
     ▼                    ▼
Fluent Answer      Extractive Notes
   with Sources     with Citations
               │
               ▼
        Streamlit UI
```

---

## 📂 Repository Structure  

```
rag-publications-assistant/
├─ app.py                     # Streamlit demo app
├─ rag/
│  ├─ ingest.py               # Load & index dataset
│  ├─ retrieve.py             # Retrieve relevant docs
│  ├─ llm.py                  # Answer synthesis (OpenAI / fallback)
│  └─ utils.py                # Helpers
├─ data/
│  └─ project_1_publications.json  # Publications dataset (20–50 docs)
├─ samples/
│  ├─ sample_question.txt
│  └─ sample_answer.md
├─ tests/
│  └─ test_retrieve.py
├─ .env.example
├─ requirements.txt
├─ LICENSE
└─ README.md
```

---

## 🚀 Quickstart  

### 1️⃣ Setup environment  
```bash
python -m venv .venv
# Windows PowerShell (if blocked, use cmd or change execution policy):
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt
```

### 2️⃣ (Optional) Configure OpenAI  
Copy `.env.example` → `.env` and add your API key:  
```
OPENAI_API_KEY=sk-xxxx
OPENAI_MODEL=gpt-4o-mini
```

If you don’t set an API key → project still works in **extractive mode**.  

### 3️⃣ Build the vector index  
```bash
python -m rag.ingest --data data/project_1_publications.json --persist_dir ./.vectorstore
```

### 4️⃣ Launch the app  
```bash
streamlit run app.py
```
Then open the local URL in your browser.  

---

## 💡 Example Questions  
- *What’s this publication about?*  
- *What models or tools were used?*  
- *Any limitations or assumptions?*  

---

## 🧪 Run Tests  
```bash
pytest -q
```

---

## 🔐 Licensing & Data Use  
- Only use publications you have rights to (check Ready Tensor’s licensing).  
- This project is released under the **Apache-2.0 License**.  
