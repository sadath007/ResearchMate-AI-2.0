
import re

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

from researchmate.llm import generate_response


embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def create_vector_store(pdf_text):

    if not pdf_text or not pdf_text.strip():
        raise ValueError("No text was extracted from the PDF.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1500,
        chunk_overlap=300
    )

    # Extract physical PDF page numbers correctly
    page_parts = re.split(
        r"--- Page (\d+) ---",
        pdf_text
    )

    documents = []

    # The split produces alternating text and page numbers
    for index in range(1, len(page_parts), 2):

        page_number = int(page_parts[index])
        page_content = page_parts[index + 1].strip()

        if not page_content:
            continue

        chunks = splitter.split_text(page_content)

        for chunk in chunks:
            documents.append(
                Document(
                    page_content=chunk,
                    metadata={"page": page_number}
                )
            )

    if not documents:
        raise ValueError("Could not create text chunks from the PDF.")

    vector_store = FAISS.from_documents(
        documents=documents,
        embedding=embeddings
    )

    return vector_store


def answer_pdf_question(vector_store, question):

    relevant_chunks = vector_store.similarity_search(
        question,
        k=8
    )

    context_parts = []

    for document in relevant_chunks:

        page_number = document.metadata.get("page", "Unknown")

        context_parts.append(
            f"PDF PAGE {page_number}:\n{document.page_content}"
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
You are ResearchMate AI 2.0, an expert academic research assistant.

Answer the user's question using the supplied document excerpts.

DOCUMENT EXCERPTS:
{context}

USER QUESTION:
{question}

INSTRUCTIONS:
1. Answer only using the supplied document excerpts.
2. Never invent facts, statistics, participant names, or conclusions.
3. Include PDF page references for factual claims.
4. Clearly separate explicitly stated facts from interpretations.
5. Never infer daily or weekly usage unless the paper explicitly states it.
6. If participant numbers or other details contradict each other,
   explicitly report the inconsistency.
7. If information is unavailable, say so.
8. Use clear academic language and structured headings.
9. Do not present an inference as an established research finding.

IMPORTANT:
The page references refer to physical PDF pages, not printed journal page numbers.
"""

    return generate_response(prompt)
