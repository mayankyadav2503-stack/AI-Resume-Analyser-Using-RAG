from pypdf import PdfReader


class SimpleDocument:
    def __init__(self, page_content, metadata=None):
        self.page_content = page_content
        self.metadata = metadata or {}


def load_pdf(pdf_path):
    reader = PdfReader(pdf_path)
    documents = []

    for page in reader.pages:
        text = page.extract_text() or ""
        if text.strip():
            documents.append(SimpleDocument(text.strip(), {"source": pdf_path}))

    return documents

