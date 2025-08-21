from __future__ import annotations
import os
from typing import List, Dict
from dotenv import load_dotenv
from openai import OpenAI

SYSTEM_PROMPT = """You are a helpful assistant that answers questions about a small corpus of technical publications.
Ground every answer in the provided context snippets. Cite sources by their `title` when relevant.
If information is missing, say so clearly instead of guessing."""

def _format_context(results: List[Dict]) -> str:
    lines = []
    for r in results:
        title = (r.get("meta") or {}).get("title") or "Publication"
        lines.append(f"[Source: {title}]\n{r['text']}")
    return "\n\n".join(lines)

def answer_with_openai(question: str, results: List[Dict]) -> str:
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    ctx = _format_context(results)
    msgs = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Question: {question}\n\nContext:\n{ctx}"},
    ]
    resp = client.chat.completions.create(model=model, messages=msgs, temperature=0.2)
    return resp.choices[0].message.content

def answer_fallback(question: str, results: List[Dict]) -> str:
    # Simple extractive synthesis
    if not results:
        return "I couldn't find relevant information in the indexed publications."
    bullets = []
    for r in results:
        title = (r.get("meta") or {}).get("title") or "Publication"
        bullets.append(f"- From **{title}**: {r['text'][:400]}...")
    return "\n".join(["Here are the most relevant notes I found:"] + bullets)

def generate_answer(question: str, results: List[Dict]) -> str:
    if os.getenv("OPENAI_API_KEY"):
        try:
            return answer_with_openai(question, results)
        except Exception as e:
            return f"(OpenAI unavailable: {e})\n\n" + answer_fallback(question, results)
    return answer_fallback(question, results)
