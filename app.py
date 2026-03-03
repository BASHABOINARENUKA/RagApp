import streamlit as st
from pipeline import run_rag_pipeline


def check_dependencies():
    """Verify that necessary third-party packages are available.

    If any imports fail, display a clear message and stop the app early.
    """
    missing = []
    for module in [
        "PyPDF2",
        "easyocr",
        "pdf2image",
        "numpy",
        "faiss",
        "ollama",
    ]:
        try:
            __import__(module)
        except ImportError:
            missing.append(module)

    if missing:
        st.error(
            "The following Python modules are missing: "
            + ", ".join(missing)
            + ". Please install them (e.g. `pip install -r requirements.txt`)"
        )
        return False
    return True


# run dependency check before rendering UI
if not check_dependencies():
    st.stop()

st.title("Modular RAG System (CPU-Friendly)")

ocr_choice = st.selectbox("OCR Model", ["EasyOCR"])
chunking_choice = st.selectbox("Chunking Method", ["Recursive", "Semantic"])
embedding_choice = st.selectbox("Embedding Model", ["MiniLM", "BGE-small"])
retriever_choice = st.selectbox("Retriever", ["Similarity", "MMR"])
llm_choice = st.selectbox("LLM (Ollama)", ["tinyllama", "phi3", "mistral", "llama3"])

uploaded_file = st.file_uploader("Upload PDF or TXT", type=["pdf", "txt"])

question = st.text_input(
    "Ask a question about the document",
    placeholder="Ask a question about the document..."
)

if st.button("Run RAG"):
    if uploaded_file is not None and question.strip():
        with st.spinner("Processing document..."):
            try:
                answer, context = run_rag_pipeline(
                    file=uploaded_file,
                    ocr_choice=ocr_choice,
                    chunking_choice=chunking_choice,
                    embedding_choice=embedding_choice,
                    retriever_choice=retriever_choice,
                    llm_choice=llm_choice,
                    question=question,
                )

                st.success("Processing complete!")

                with st.expander("Retrieved Context"):
                    st.markdown(context)

                st.subheader("Answer")
                st.write(answer)

            except Exception as e:
                st.error(f"Error occurred: {str(e)}")
    else:
        st.warning("Please upload a file and enter a question.")
