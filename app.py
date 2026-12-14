from pathlib import Path
import streamlit as st
from src.charts import build_financial_comparison_chart
from src.rag_engine import FinSightRAGEngine

st.set_page_config(
    page_title="FinSight — Financial Report Intelligence",
    page_icon="📊",
    layout="wide",
)

INDEX_DIR = Path("index")


@st.cache_resource
def load_engine() -> FinSightRAGEngine:
    return FinSightRAGEngine(index_dir=INDEX_DIR)


def main():
    st.title("📊 FinSight — Financial Report Intelligence Platform")
    st.caption(
        "Page-grounded RAG Q&A and financial comparison across Infosys & TCS FY 2025–26 Annual Reports"
    )

    if not (INDEX_DIR / "finsight.faiss").exists() or not (INDEX_DIR / "records.json").exists():
        st.error("FAISS index not found in `index/`. Run `ingest.py` first.")
        st.stop()

    engine = load_engine()

    with st.sidebar:
        st.header("Query Settings")
        selected_companies = st.multiselect(
            "Companies",
            options=["Infosys", "TCS"],
            default=["Infosys", "TCS"],
        )
        top_k = st.slider("Top-K Passages per Company", min_value=1, max_value=5, value=3)
        st.divider()
        st.markdown(f"**Indexed Chunks:** `{len(engine.records):,}`")
        st.markdown("**Embedding Model:** `all-MiniLM-L6-v2`")

    tab_qa, tab_charts = st.tabs(["🔍 RAG Q&A & Citations", "📈 Financial Comparison"])

    with tab_qa:
        sample_queries = [
            "Compare FY 2026 revenue, operating margin, and AI strategy",
            "What was net profit and operating cash flow in FY 2026?",
            "What are the key risks and governance highlights?",
        ]
        choice = st.selectbox("Sample Questions", ["Custom question..."] + sample_queries)
        default_question = "" if choice == "Custom question..." else choice
        question = st.text_input(
            "Ask a question across the annual reports:",
            value=default_question,
            placeholder="e.g., Compare operating margins and AI initiatives in FY 2025–26",
        )

        if st.button("Run Analysis", type="primary") and question.strip():
            if not selected_companies:
                st.warning("Please select at least one company in the sidebar.")
            else:
                with st.spinner("Searching FAISS index and building cited summary..."):
                    retrieved = engine.retrieve_per_company(
                        question.strip(), selected_companies, top_k=top_k
                    )
                    answer = engine.build_grounded_answer(question.strip(), retrieved)

                st.markdown(answer)
                st.divider()
                st.subheader("📚 Retrieved Evidence & Page Numbers")

                cols = st.columns(len(selected_companies))
                for col, comp in zip(cols, selected_companies):
                    with col:
                        st.markdown(f"#### {comp}")
                        for hit in retrieved[comp]:
                            with st.expander(
                                f"Page {hit['page']} • Score: {hit['score']:.3f}",
                                expanded=True,
                            ):
                                st.write(hit["text"])

    with tab_charts:
        st.subheader("FY 2025–26 Financial Comparison (Infosys vs. TCS)")
        st.plotly_chart(build_financial_comparison_chart(), width="stretch")


if __name__ == "__main__":
    main()