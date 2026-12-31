from app.database.models import RiskLevel


def recommend_action(risk_level: RiskLevel) -> dict:
    if risk_level == RiskLevel.HIGH:
        return {"action": "manual_review", "priority": "immediate"}
    if risk_level == RiskLevel.MEDIUM:
        return {"action": "secondary_verification", "priority": "standard"}
    return {"action": "monitor", "priority": "low"}
