from datetime import datetime

from app.database.models import Transaction
from app.utils.config import settings


def detect_suspicious_conditions(
    transaction: Transaction,
    transaction_history: list[Transaction] | None = None,
) -> list[dict]:
    history = transaction_history or []
    triggered: list[dict] = []

    if transaction.amount > settings.high_amount_threshold:
        triggered.append({
            "rule": "high_value",
            "description": "Transaction amount exceeds the configured threshold.",
        })

    timestamp = transaction.timestamp or datetime.now()
    if 0 <= timestamp.hour <= 4:
        triggered.append({
            "rule": "unusual_time",
            "description": "Transaction occurred between midnight and 4 AM.",
        })

    if transaction.account_balance - transaction.amount < settings.low_balance_threshold:
        triggered.append({
            "rule": "low_remaining_balance",
            "description": "Remaining balance falls below the configured minimum.",
        })

    return triggered
