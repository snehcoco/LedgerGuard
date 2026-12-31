from fastapi import APIRouter, HTTPException

from app.backend.services.transaction_service import process_transaction
from app.database.models import Transaction
from app.database.repository import (
    add_investigation,
    add_transaction,
    get_transaction,
    get_transactions,
)

router = APIRouter(prefix="/transactions", tags=["transactions"])


@router.post("")
def analyze_transaction(transaction: Transaction) -> dict:
    transaction_history = get_transactions()
    result = process_transaction(transaction, transaction_history)
    add_transaction(transaction)
    add_investigation({
        **result,
        "account_id": transaction.account_id,
        "amount": transaction.amount,
        "location": transaction.location,
        "timestamp": (transaction.timestamp or __import__("datetime").datetime.now()).isoformat(),
        "transaction_type": transaction.transaction_type,
    })
    return result


@router.get("")
def list_transactions() -> list[dict]:
    return [
        transaction.model_dump(mode="json")
        for transaction in get_transactions()
    ]


@router.get("/{transaction_id}")
def get_transaction_details(transaction_id: str) -> dict:
    transaction = get_transaction(transaction_id)
    if transaction is None:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return transaction.model_dump(mode="json")
