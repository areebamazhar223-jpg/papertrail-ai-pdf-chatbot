import os
from langchain_community.vectorstores import FAISS
from backend.services.embeddings import get_embeddings
from backend.core.config import VECTORSTORE_DIR


def create_vector_store(documents):
    embeddings = get_embeddings()

    vector_store = FAISS.from_documents(
        documents=documents,
        embedding=embeddings
    )

    os.makedirs(VECTORSTORE_DIR, exist_ok=True)

    vector_store.save_local(VECTORSTORE_DIR)

    return vector_store


def load_vector_store():
    embeddings = get_embeddings()

    if not os.path.exists(VECTORSTORE_DIR):
        raise FileNotFoundError("Vector store not found. Upload a PDF first.")

    return FAISS.load_local(
        VECTORSTORE_DIR,
        embeddings,
        allow_dangerous_deserialization=True
    )