import json
import re
from pathlib import Path
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

INDEX_DIR = Path("index")
model = SentenceTransformer("all-MiniLM-L6-v2")
index = faiss.read_index(str(INDEX_DIR / "finsight.faiss"))
with open(INDEX_DIR / "records.json", encoding="utf-8") as f:
    records = json.load(f)


def clean_text(raw: str) -> str:
    text = " ".join(raw.split())
    text = re.sub(r"\s*,\s*", ",", text)
    text = re.sub(r"\s+([a-z])", lambda m: m.group(1), text)
    return text


def search_company(question: str, company: str, k: int = 3):
    q_vec = model.encode([question], normalize_embeddings=True).astype("float32")
    scores, indices = index.search(q_vec, len(records))
    hits = []
    for score, idx in zip(scores[0], indices[0]):
        if idx == -1:
            continue
        rec = records[idx]
        if rec["company"] == company:
            hits.append((float(score), rec))
            if len(hits) == k:
                break
    return hits


while True:
    question = input("\nAsk a question (or type 'exit'): ").strip()
    if not question or question.lower() == "exit":
        break
    for comp in ["Infosys", "TCS"]:
        print(f"\n=== {comp} ===")
        for score, rec in search_company(question, comp, k=3):
            print(f"[Page {rec['page']} | score={score:.3f}] {clean_text(rec['text'])[:450]}...")