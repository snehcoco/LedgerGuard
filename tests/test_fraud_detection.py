from datetime import datetime

from app.backend.services.fraud_detection import detect_suspicious_conditions
from app.database.models import Transaction


def test_high_amount_and_unusual_time_are_detected():
    transaction = Transaction(
        transaction_id="TX-1",
        account_id="ACC-1",
        amount=75000,
        location="New York",
        timestamp=datetime(2026, 1, 10, 2, 30),
        account_balance=100000,
    )

    triggered = detect_suspicious_conditions(transaction)
    rule_names = {rule["rule"] for rule in triggered}

    assert "high_value" in rule_names
    assert "unusual_time" in rule_names
