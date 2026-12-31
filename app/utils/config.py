import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    groq_api_key: str = os.getenv("GROQ_API_KEY", "")
    llm_model: str = os.getenv("LLM_MODEL", "llama-3.1-8b-instant")
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./ledgerguard.db")
    embedding_model: str = os.getenv(
        "EMBEDDING_MODEL",
        "sentence-transformers/all-MiniLM-L6-v2",
    )
    vector_store_path: str = os.getenv("VECTOR_STORE_PATH", "./vector_store")
    high_amount_threshold: float = float(os.getenv("HIGH_AMOUNT_THRESHOLD", "50000"))
    low_balance_threshold: float = float(os.getenv("LOW_BALANCE_THRESHOLD", "0"))


settings = Settings()
