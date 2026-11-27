
from langchain_community.document_loaders import PyPDFLoader

def load_pdf(file_path: str):
    loader = PyPDFLoader(file_path)
    documents = loader.load()

    if not documents:
        raise ValueError("No readable text found in PDF")

    return documents
