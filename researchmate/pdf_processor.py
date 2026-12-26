from pypdf import PdfReader
from io import BytesIO

def extract_pdf_text(uploaded_file):
    try:
        reader = PdfReader(BytesIO(uploaded_file.getvalue()))
        text = ""
        for number, page in enumerate(reader.pages, 1):
            text += f"\n\n--- Page {number} ---\n{page.extract_text() or ''}"
        return text
    except Exception as error:
        return f"PDF extraction error: {error}"
