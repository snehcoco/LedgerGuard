from pathlib import Path

from langchain_community.vectorstores import FAISS

from app.rag.embeddings import get_embeddings
from app.utils.config import settings


def create_vector_store(documents):
    embeddings = get_embeddings()
    return FAISS.from_documents(documents, embeddings)


def save_vector_store(vector_store) -> None:
    Path(settings.vector_store_path).mkdir(parents=True, exist_ok=True)
    vector_store.save_local(settings.vector_store_path)


def load_vector_store():
    return FAISS.load_local(
        settings.vector_store_path,
        get_embeddings(),
        allow_dangerous_deserialization=True,
    )
