import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.rag_engine import FinSightRAGEngine


def run_evaluation(k: int = 3) -> None:
    engine = FinSightRAGEngine(index_dir=Path("index"))
    with open("tests/test_dataset.json", encoding="utf-8") as f:
        dataset = json.load(f)

    total = len(dataset)
    hits_at_k = 0
    reciprocal_ranks = []
    keyword_recalls = []
    rows = []

    for item in dataset:
        retrieved = engine.retrieve_per_company(item["question"], [item["company"]], top_k=k)[
            item["company"]
        ]
        first_rank = None
        matched = set()

        for rank, chunk in enumerate(retrieved, start=1):
            text_low = chunk["text"].lower()
            for kw in item["expected_keywords"]:
                if kw.lower() in text_low:
                    matched.add(kw)
                    if first_rank is None:
                        first_rank = rank

        is_hit = 1 if first_rank is not None else 0
        hits_at_k += is_hit
        reciprocal_ranks.append((1.0 / first_rank) if first_rank else 0.0)
        recall = len(matched) / len(item["expected_keywords"])
        keyword_recalls.append(recall)

        rows.append(
            {
                "id": item["id"],
                "company": item["company"],
                "hit_at_k": is_hit,
                "first_rank": first_rank,
                "keyword_recall": round(recall, 3),
                "top_pages": [c["page"] for c in retrieved],
                "top_score": round(retrieved[0]["score"], 4) if retrieved else 0.0,
            }
        )

    summary = {
        "top_k": k,
        "total_queries": total,
        "hit_rate_at_k": round(hits_at_k / total, 4),
        "mrr_at_k": round(sum(reciprocal_ranks) / total, 4),
        "avg_keyword_recall": round(sum(keyword_recalls) / total, 4),
        "details": rows,
    }

    Path("results").mkdir(exist_ok=True)
    out_path = Path("results/eval_results.json")
    out_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    run_evaluation(k=3)