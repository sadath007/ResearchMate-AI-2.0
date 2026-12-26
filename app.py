
import streamlit as st
from pathlib import Path

from researchmate.researcher import conduct_research
from researchmate.pdf_processor import extract_pdf_text
from researchmate.rag_pipeline import (
    create_vector_store,
    answer_pdf_question
)

st.set_page_config(
    page_title="ResearchMate AI 2.0",
    page_icon="🔬",
    layout="wide"
)

st.markdown("""
<style>
.stApp { background-color: #10131c; color: white; }
[data-testid="stSidebar"] { background-color: #191e2b; }
h1, h2, h3 { color: white; }
.stButton button {
    background-color: #7057ff;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 22px;
}
.stTextArea textarea {
    background-color: #191e2b;
    color: white;
}
</style>
""", unsafe_allow_html=True)

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "pdf_name" not in st.session_state:
    st.session_state.pdf_name = None

if "pdf_path" not in st.session_state:
    st.session_state.pdf_path = None

with st.sidebar:
    st.title("🔬 ResearchMate")
    st.caption("AI Research Assistant 2.0")
    st.divider()

    page = st.radio(
        "Navigation",
        ["Home", "AI Research", "PDF Assistant", "About"]
    )

    st.divider()
    st.caption("Powered by Groq AI")

if page == "Home":
    st.title("🔬 ResearchMate AI 2.0")
    st.subheader("Your Intelligent Research Companion")

    st.write(
        "Explore research topics, analyze web information, "
        "and understand research papers using AI."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)
    col1.metric("AI Engine", "Groq")
    col2.metric("Web Research", "Active")
    col3.metric("Version", "2.0")

    st.info("Choose a feature from the sidebar to begin.")

elif page == "AI Research":
    st.title("🧪 AI Research Workspace")

    question = st.text_area(
        "Enter your research topic",
        placeholder="Applications of Generative AI in healthcare...",
        height=130
    )

    if st.button("🚀 Generate Research", type="primary"):
        if question.strip():
            with st.spinner("Searching and analyzing information..."):
                research = conduct_research(question)

            st.subheader("📚 Research Output")
            st.markdown(research["answer"])

            st.divider()
            st.subheader("🔗 Research Sources")

            if research["sources"]:
                for index, source in enumerate(research["sources"], 1):
                    st.markdown(
                        f"**[{index}] [{source['title']}]"
                        f"({source['url']})**"
                    )
                    st.write(source["snippet"])
            else:
                st.warning("No web sources were found.")
        else:
            st.warning("Please enter a research topic.")

elif page == "PDF Assistant":
    st.title("📄 PDF Research Assistant")
    st.write("Upload a research paper and ask questions about its content.")

    uploaded_file = st.file_uploader(
        "Upload your research paper",
        type=["pdf"]
    )

    if uploaded_file:
        st.write(f"Selected document: **{uploaded_file.name}**")

        if st.button("📚 Process PDF", type="primary"):
            with st.spinner("Saving PDF and processing document..."):
                try:
                    pdf_folder = Path("uploaded_pdfs")
                    pdf_folder.mkdir(exist_ok=True)

                    safe_filename = Path(uploaded_file.name).name
                    pdf_path = pdf_folder / safe_filename
                    pdf_path.write_bytes(uploaded_file.getvalue())

                    pdf_text = extract_pdf_text(uploaded_file)

                    if pdf_text.startswith("PDF extraction error:"):
                        st.error(pdf_text)
                    elif not pdf_text.strip():
                        st.error("No readable text found in this PDF.")
                    else:
                        vector_store = create_vector_store(pdf_text)

                        st.session_state.vector_store = vector_store
                        st.session_state.pdf_name = uploaded_file.name
                        st.session_state.pdf_path = str(pdf_path)

                        st.success("PDF processed successfully!")
                        st.info(f"Saved PDF copy: {pdf_path}")

                except Exception as error:
                    st.error(f"PDF processing error: {error}")

    if st.session_state.vector_store is not None:
        st.divider()

        st.success(f"Active document: {st.session_state.pdf_name}")

        pdf_question = st.text_input(
            "Ask a question about your PDF",
            placeholder="What is the main objective of this paper?"
        )

        if st.button("💬 Ask PDF Assistant"):
            if pdf_question.strip():
                with st.spinner("Finding relevant information..."):
                    answer = answer_pdf_question(
                        st.session_state.vector_store,
                        pdf_question
                    )

                st.subheader("🤖 AI Answer")
                st.markdown(answer)
            else:
                st.warning("Please enter a question.")

elif page == "About":
    st.title("About ResearchMate AI 2.0")

    st.write("""
    ResearchMate AI 2.0 is an AI-powered research assistant.

    ### Technologies Used
    - Python
    - Streamlit
    - Groq LLM
    - LangChain
    - Retrieval-Augmented Generation (RAG)
    - FAISS
    - Hugging Face Embeddings
    - DuckDuckGo Web Search

    ### Features
    - AI-powered research responses
    - Live web search
    - Research source links
    - PDF text extraction
    - Document embeddings
    - PDF question answering
    """)