import json
import re
from pathlib import Path
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

INDEX_DIR = Path("index")
MODEL_NAME = "all-MiniLM-L6-v2"


class FinSightRAGEngine:
    def __init__(self, index_dir: Path = INDEX_DIR, model_name: str = MODEL_NAME):
        self.index_dir = Path(index_dir)
        self.model = SentenceTransformer(model_name)
        self.index = faiss.read_index(str(self.index_dir / "finsight.faiss"))
        with open(self.index_dir / "records.json", encoding="utf-8") as f:
            self.records = json.load(f)

    @staticmethod
    def clean_text(raw: str) -> str:
        text = " ".join(raw.split())
        text = re.sub(r"(?<=\d)\s*,\s*(?=\d)", ",", text)
        text = re.sub(r"(?<=\d)\s+(?=\d)", "", text)
        return text

    def retrieve_per_company(
        self, question: str, companies: list[str], top_k: int = 3
    ) -> dict[str, list[dict]]:
        q_vec = self.model.encode([question], normalize_embeddings=True).astype("float32")
        scores, indices = self.index.search(q_vec, len(self.records))
        results = {c: [] for c in companies}

        for score, idx in zip(scores[0], indices[0]):
            if idx == -1:
                continue
            rec = self.records[idx]
            comp = rec.get("company")
            if comp in results and len(results[comp]) < top_k:
                results[comp].append(
                    {
                        "score": float(score),
                        "page": rec.get("page"),
                        "chunk_id": rec.get("chunk_id"),
                        "text": self.clean_text(rec.get("text", "")),
                    }
                )
            if all(len(results[c]) >= top_k for c in companies):
                break

        return results

    def build_grounded_answer(self, question: str, retrieved: dict[str, list[dict]]) -> str:
        q_terms = {w.lower() for w in re.findall(r"[a-zA-Z]{3,}", question)} - {
            "what", "was", "were", "the", "and", "for", "with", "from", "compare", "how", "about"
        }
        lines = ["### Grounded Comparison Summary (Page-Cited)"]

        for comp, hits in retrieved.items():
            lines.append(f"\n**{comp} (FY 2025–26 Annual Report):**")
            if not hits:
                lines.append("- No relevant passages retrieved.")
                continue

            for h in hits:
                sentences = re.split(r"(?<=[.!?])\s+", h["text"])
                best_sent = h["text"][:280]
                best_score = -1

                for s in sentences:
                    s_clean = s.strip()
                    if len(s_clean) < 25:
                        continue
                    s_words = {w.lower() for w in re.findall(r"[a-zA-Z]{3,}", s_clean)}
                    overlap = len(q_terms & s_words)
                    has_digits = 1 if re.search(r"\d", s_clean) else 0
                    score = overlap * 2 + has_digits
                    if score > best_score:
                        best_score = score
                        best_sent = s_clean

                lines.append(f"- {best_sent[:320]} *(Source: {comp}, Page {h['page']})*")

        return "\n".join(lines)