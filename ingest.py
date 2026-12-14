import json
from pathlib import Path
import faiss
import numpy as np
import pymupdf
from sentence_transformers import SentenceTransformer

DOCS = [
    {"path": "data/raw/infosys-1.pdf", "company": "Infosys"},
    {"path": "data/raw/tcs1.pdf", "company": "TCS"},
]
INDEX_DIR = Path("index")
INDEX_DIR.mkdir(exist_ok=True)


def chunk_text(text: str, chunk_size: int = 800, overlap: int = 120):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        piece = text[start:end].strip()
        if piece:
            chunks.append(piece)
        start += max(1, chunk_size - overlap)
    return chunks


records = []
for doc_info in DOCS:
    pdf = pymupdf.open(doc_info["path"])
    for page_idx, page in enumerate(pdf):
        text = page.get_text("text")
        for chunk_idx, piece in enumerate(chunk_text(text)):
            records.append(
                {
                    "company": doc_info["company"],
                    "page": page_idx + 1,
                    "chunk_id": f"{doc_info['company']}_p{page_idx + 1}_{chunk_idx}",
                    "text": piece,
                }
            )

print(f"Extracted {len(records)} chunks. Generating embeddings...")
model = SentenceTransformer("all-MiniLM-L6-v2")
texts = [r["text"] for r in records]
embeddings = model.encode(texts, batch_size=64, show_progress_bar=True, normalize_embeddings=True)
embeddings = np.asarray(embeddings, dtype="float32")

index = faiss.IndexFlatIP(embeddings.shape[1])
index.add(embeddings)

faiss.write_index(index, str(INDEX_DIR / "finsight.faiss"))
with open(INDEX_DIR / "records.json", "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False)

print(f"Done! Indexed {len(records)} chunks into index/finsight.faiss")