# FinSight
Financial Report Analysis Assistant
**FinSight** is a Retrieval-Augmented Generation (RAG) financial research prototype that answers questions on company annual reports, compares disclosures across reports, and generates technical report summaries with traceable citations.

It retrieves relevant passages from indexed annual report PDFs and provides cited answers, abstention when supporting evidence is missing, comparative charts, and an interactive Streamlit web application.

**Research prototype notice:** This project was developed using publicly available company annual report PDFs (`infosys-1.pdf` and `tcs1.pdf`). It is not validated for financial advice or investment decisions.

## Features
- Evidence-grounded question answering across indexed annual reports:
  - Infosys annual report (`infosys-1.pdf`)
  - TCS annual report (`tcs1.pdf`)
- Traceable source citations for retrieved passages.
- Abstention when supporting evidence is not present in the knowledge base.
- Cross-company comparison visualization (`finsight_comparison.html`).
- Interactive Streamlit web application and technical report export (`reports/FinSight_Technical_Report.pdf`).

## Knowledge Base
- Indexed chunks: **3,927**
- Vector index: `index/finsight.faiss`
- Embeddings: `sentence-transformers` (`all-MiniLM-L6-v2`) with `pymupdf` PDF ingestion.

Source documents (`data/raw/`) are placed locally for ingestion and indexing. Please obtain original filings directly from their official investor-relations sources and follow applicable terms.

## Evaluation and Results
The retrieval and RAG pipeline was evaluated across six benchmark queries using `tests/evaluate_rag.py`.

| Metric | Evaluation scope | Score |
|---|---|---:|
| Hit Rate | Six benchmark queries | **1.00** |
| MRR@3 | Six benchmark queries | **1.00** |
| Avg Keyword Recall | Six benchmark queries | **0.8889** |

**Important:** These results are from the six-query benchmark evaluation over the local FinSight index. They should be independently re-run when changing chunking, retrieval parameters, or documents, and do not establish real-world financial or investment performance.

## Installation
The application was successfully tested locally on Windows.

1. Open Command Prompt in the project folder.

2. Install dependencies:

python -m pip install -r requirements.txt
3. Run ingestion, evaluation, and the application:

python ingest.py
python tests/evaluate_rag.py
python -m streamlit run finsight_app.py
4. Open http://localhost:8501 in your browser.

## Project Structure

finsight/

|-- finsight_app.py

|-- ingest.py

|-- query.py

|-- finsight_comparison.html

|-- requirements.txt

|-- README.md

|-- data/

|   |-- raw/

|-- index/

|   |-- finsight.faiss

|-- tests/

|   |-- evaluate_rag.py

|-- reports/

|   |-- FinSight_Technical_Report.pdf

## Limitations and Future Improvements
- Expand evaluation beyond the initial six-query benchmark set with additional out-of-scope abstention cases.
- Improve extraction for dense multi-column financial tables and footnotes.
- Add automated regression checks for chunking and retrieval settings.
- Support additional reporting periods and companies.

## Acknowledgements
- Infosys and TCS annual report filings.
- PyMuPDF and Sentence-Transformers.
- FAISS and Plotly.
- Streamlit and FPDF2.

## License
Please check the source report and model terms before redistribution. A separate license for the project code may be added after reviewing applicable rights.
