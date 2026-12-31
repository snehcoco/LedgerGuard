from langchain_huggingface import HuggingFaceEmbeddings

from app.utils.config import settings


def get_embeddings() -> HuggingFaceEmbeddings:
    return HuggingFaceEmbeddings(model_name=settings.embedding_model)
