from datetime import datetime, timedelta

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

    account_history = [
        item for item in history
        if item.account_id == transaction.account_id
    ]
    known_locations = {item.location.lower() for item in account_history}
    if known_locations and transaction.location.lower() not in known_locations:
        triggered.append({
            "rule": "unusual_location",
            "description": "Transaction location differs from previously recorded locations.",
        })

    timestamp = transaction.timestamp or datetime.now()
    recent_count = sum(
        1
        for item in account_history
        if item.timestamp
        and timestamp - timedelta(minutes=30) <= item.timestamp <= timestamp
    )
    if recent_count >= 2:
        triggered.append({
            "rule": "frequent_transactions",
            "description": "Multiple transactions occurred for this account within 30 minutes.",
        })

    return triggered
