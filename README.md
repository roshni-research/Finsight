# PaperPilot
Agentic Research Paper Assistant & RAG Synthesizer
**PaperPilot** is a Retrieval-Augmented Generation (RAG) and agentic research assistant prototype for indexing, querying, and synthesizing insights from research papers with grounded citations.

It combines local vector retrieval (`ChromaDB`), Gemini models, an agentic orchestrator, a 10-scenario evaluation suite, a Streamlit interface, and a 12-section technical report (`reports/PaperPilot_Project_Report.pdf`).

**Research prototype notice:** This project was developed for research exploration and academic demonstration. Outputs should be verified against primary sources and are not validated for production or clinical/financial decisions.

## Features
- Local document indexing and semantic retrieval with `ChromaDB`.
- Multi-step agentic orchestration and grounded citations.
- Automated evaluation across **10 test scenarios** (`tests/`).
- GitHub Actions CI workflow for automated checks.
- Interactive **Streamlit** web application (`app.py`) and 12-section report (`reports/PaperPilot_Project_Report.pdf`).

## Installation
The application was successfully tested locally on Windows.

1. Open Command Prompt in the project folder.

2. Install dependencies:

python -m pip install -r requirements.txt
3. Configure environment variables from `.env.example` and run the application:

python -m streamlit run app.py
4. Open http://localhost:8501 in your browser.

## Project Structure

PaperPilot/

|-- app.py

|-- requirements.txt

|-- .env.example

|-- .gitignore

|-- README.md

|-- tests/

|-- reports/

|   |-- PaperPilot_Project_Report.pdf

## Limitations and Future Improvements
- Expand benchmark coverage beyond the initial 10 evaluation scenarios.
- Improve citation verification and handling of dense tables/figures in PDFs.
- Add broader edge-case handling for missing context and abstention.

## Acknowledgements
- Research papers and open-source RAG/agentic tooling.
- ChromaDB, Google Gemini API, and Streamlit.
- FPDF2.

## License
Please check the terms of underlying papers, datasets, and APIs before redistribution. A separate license for the project code may be added after reviewing applicable rights.
