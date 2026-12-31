from app.rag.retriever import retrieve_context


def research_fraud_indicators(query: str) -> list[dict]:
    return retrieve_context(query)
