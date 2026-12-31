from fastapi import FastAPI

from app.backend.routes.investigations import router as investigations_router
from app.backend.routes.knowledge_base import router as knowledge_router
from app.backend.routes.transactions import router as transactions_router

app = FastAPI(
    title="LedgerGuard API",
    description="Rule-based fraud detection with agentic investigation and RAG.",
    version="0.1.0",
)

app.include_router(transactions_router)
app.include_router(investigations_router)
app.include_router(knowledge_router)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
