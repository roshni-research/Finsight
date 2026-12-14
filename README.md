\# FinSight — Financial Report Intelligence Platform



FinSight is an end-to-end Retrieval-Augmented Generation (RAG) and financial analytics platform designed to query, compare, and visualize multi-hundred-page corporate annual reports (\*\*Infosys\*\* and \*\*TCS\*\* Integrated Annual Reports for \*\*FY 2025–26\*\*) with page-level citation grounding.



\## Architecture \& Workflow



1\. \*\*PDF Ingestion \& Page-Aware Chunking (`ingest.py`)\*\*

&#x20;  - Extracts text page-by-page using \*\*PyMuPDF (`pymupdf`)\*\* from `data/raw/infosys-1.pdf` and `data/raw/tcs1.pdf`.

&#x20;  - Creates overlapping text chunks tagged with `company`, `page`, and `chunk\_id` metadata.

2\. \*\*Vector Indexing (`index/finsight.faiss` \& `index/records.json`)\*\*

&#x20;  - Encodes \*\*3,927 chunks\*\* using `sentence-transformers` (`all-MiniLM-L6-v2`) with normalized embeddings and FAISS similarity search.

3\. \*\*Balanced Cross-Company Retrieval \& Grounding (`src/rag\_engine.py`)\*\*

&#x20;  - Retrieves top-$k$ passages per selected company so larger reports never crowd out peer comparisons.

&#x20;  - Normalizes split number formatting in PDFs and attaches explicit page numbers to every citation.

4\. \*\*Interactive Web Application \& Charts (`app.py`, `src/charts.py`, `finsight\_app.py`)\*\*

&#x20;  - Provides a \*\*Streamlit\*\* interface with cross-company RAG Q\&A, expandable page evidence cards, and \*\*Plotly\*\* financial comparison charts.

5\. \*\*Automated Retrieval Evaluation (`tests/evaluate\_rag.py`)\*\*

&#x20;  - Benchmarks retrieval accuracy on FY 2025–26 queries and exports results to `results/eval\_results.json`.



\## Evaluation Summary (`top\_k = 3`, 6 FY 2025–26 Queries)



| Metric | Score | Notes |

| :--- | :---: | :--- |

| \*\*Hit Rate @ 3\*\* | \*\*1.0000\*\* (6/6) | Relevant page retrieved in top 3 for every query |

| \*\*MRR @ 3\*\* | \*\*1.0000\*\* | First relevant match ranked #1 across all 6 queries |

| \*\*Avg. Keyword Recall\*\* | \*\*0.8889\*\* | 1.000 on Q2, Q3, Q4, Q6; 0.667 on Q1 \& Q5 |



\## Project Structure



```text

finsight/

├── data/

│   └── raw/

│       ├── infosys-1.pdf          # Infosys Integrated Annual Report 2025-26

│       └── tcs1.pdf               # TCS Integrated Annual Report 2025-26

├── index/

│   ├── finsight.faiss             # FAISS vector index (3,927 chunks)

│   └── records.json               # Chunk text + company/page metadata

├── src/

│   ├── rag\_engine.py              # Balanced retrieval \& page-cited synthesis

│   └── charts.py                  # Interactive Plotly comparison charts

├── tests/

│   ├── test\_dataset.json          # FY 2025-26 evaluation queries

│   └── evaluate\_rag.py            # Hit@K, MRR@K \& keyword recall runner

├── results/

│   └── eval\_results.json          # Saved evaluation output

├── app.py                         # Streamlit web application

├── finsight\_app.py                # CLI Q\&A + standalone HTML chart generator

├── ingest.py                      # PDF ingestion \& FAISS indexing script

├── query.py                       # CLI retrieval sanity check

└── requirements.txt               # Python package dependencies

