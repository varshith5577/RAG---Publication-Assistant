from __future__ import annotations
import os, re, json
from typing import List, Dict, Any

def getenv_str(name: str, default: str | None = None) -> str | None:
    v = os.getenv(name, default)
    return v

def clean_text(s: str) -> str:
    if not s:
        return ""
    s = re.sub(r"\s+", " ", s).strip()
    return s

def to_chunks(text: str, max_tokens: int = 350) -> list[str]:
    # Simple length-based chunker (by words) for short fields
    words = text.split()
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= max_tokens:
            chunks.append(" ".join(cur))
            cur = []
    if cur:
        chunks.append(" ".join(cur))
    return chunks
