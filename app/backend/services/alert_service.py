from app.database.models import RiskLevel


def create_alert(transaction_id: str, risk_level: RiskLevel) -> dict:
    return {
        "transaction_id": transaction_id,
        "priority": "immediate" if risk_level == RiskLevel.HIGH else "standard",
        "status": "pending_review" if risk_level != RiskLevel.LOW else "closed",
    }
