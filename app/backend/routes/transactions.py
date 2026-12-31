from fastapi import APIRouter

from app.backend.services.transaction_service import process_transaction
from app.database.models import Transaction

router = APIRouter(prefix="/transactions", tags=["transactions"])


@router.post("")
def analyze_transaction(transaction: Transaction) -> dict:
    return process_transaction(transaction)
