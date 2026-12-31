from pathlib import Path

from app.rag.vector_store import load_vector_store


def retrieve_context(query: str, k: int = 4) -> list[dict]:
    if not Path("./vector_store").exists():
        return []
    vector_store = load_vector_store()
    documents = vector_store.similarity_search(query, k=k)
    return [
        {
            "content": document.page_content,
            "metadata": document.metadata,
        }
        for document in documents
    ]
