import json
import re
from pathlib import Path
import faiss
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from sentence_transformers import SentenceTransformer

INDEX_DIR = Path("index")
MODEL_NAME = "all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL_NAME)
index = faiss.read_index(str(INDEX_DIR / "finsight.faiss"))
with open(INDEX_DIR / "records.json", encoding="utf-8") as f:
    records = json.load(f)


def clean_text(raw: str) -> str:
    text = " ".join(raw.split())
    text = re.sub(r"(?<=\d)\s*,\s*(?=\d)", ",", text)
    text = re.sub(r"(?<=\d)\s+(?=\d)", "", text)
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


def extract_key_lines(text: str):
    pattern = (
        r"(?:revenue|net profit|profit for the year|operating margin|ebit margin|"
        r"operating cash|cash flows? from operating|headcount|ai\b)[^.\n]{0,80}"
    )
    found = [m.strip() for m in re.findall(pattern, text, flags=re.IGNORECASE)]
    # Deduplicate while preserving order
    seen = set()
    unique = []
    for item in found:
        key = item.lower()
        if key not in seen:
            seen.add(key)
            unique.append(item)
    return unique[:4]


def build_comparison_chart(out_path: str = "finsight_comparison.html"):
    # FY 2025-26 consolidated figures (INR crore and USD billion)
    metrics_inr = ["Revenue (₹ Cr)", "Net Profit (₹ Cr)", "Operating Cash Flow (₹ Cr)"]
    infosys_inr = [178650, 29440, 35500]  # verify exact OCF line from Infosys cash flow statement
    tcs_inr = [267021, 52800, 52094]      # verify exact net profit line from TCS consolidated P&L

    fig = make_subplots(
        rows=1,
        cols=2,
        subplot_titles=("FY 2025–26 Key Financials (₹ Crore)", "FY 2025–26 Operating / EBIT Margin (%)"),
        column_widths=[0.68, 0.32],
    )

    fig.add_trace(
        go.Bar(name="Infosys", x=metrics_inr, y=infosys_inr, marker_color="#1f77b4"),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Bar(name="TCS", x=metrics_inr, y=tcs_inr, marker_color="#ff7f0e"),
        row=1,
        col=1,
    )

    fig.add_trace(
        go.Bar(
            name="Infosys Margin",
            x=["Operating Margin (%)"],
            y=[20.8],
            marker_color="#1f77b4",
            showlegend=False,
        ),
        row=1,
        col=2,
    )
    fig.add_trace(
        go.Bar(
            name="TCS Margin",
            x=["Operating Margin (%)"],
            y=[25.0],
            marker_color="#ff7f0e",
            showlegend=False,
        ),
        row=1,
        col=2,
    )

    fig.update_layout(
        title="FinSight: Infosys vs. TCS (FY 2025–26)",
        barmode="group",
        template="plotly_white",
        height=480,
    )
    fig.write_html(out_path)
    print(f"\nSaved chart to {out_path}")


def run_cli():
    build_comparison_chart()
    print("\nFinSight ready. Ask comparison questions or type 'exit'.")
    while True:
        question = input("\nAsk a question (or type 'exit'): ").strip()
        if not question or question.lower() == "exit":
            break

        for comp in ["Infosys", "TCS"]:
            print(f"\n================ {comp} ================")
            hits = search_company(question, comp, k=3)
            for score, rec in hits:
                cleaned = clean_text(rec["text"])
                print(f"[Page {rec['page']} | score={score:.3f}] {cleaned[:320]}...")
                for line in extract_key_lines(cleaned):
                    print(f"   • {line}")


if __name__ == "__main__":
    run_cli()