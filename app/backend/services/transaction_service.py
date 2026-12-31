from app.backend.services.alert_service import create_alert
from app.backend.services.fraud_detection import detect_suspicious_conditions
from app.backend.services.risk_assessment import assess_risk
from app.database.models import Transaction


def process_transaction(
    transaction: Transaction,
    transaction_history: list[Transaction] | None = None,
) -> dict:
    triggered = detect_suspicious_conditions(transaction, transaction_history)
    score, level = assess_risk(triggered)
    alert = create_alert(transaction.transaction_id, level)
    return {
        "transaction_id": transaction.transaction_id,
        "risk_score": score,
        "risk_level": level,
        "triggered_rules": triggered,
        "alert": alert,
    }
