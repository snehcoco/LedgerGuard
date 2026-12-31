from app.backend.services.risk_assessment import assess_risk
from app.database.models import RiskLevel


def test_high_risk_assessment():
    score, level = assess_risk([
        {"rule": "high_value"},
        {"rule": "unusual_time"},
        {"rule": "low_remaining_balance"},
    ])

    assert score >= 70
    assert level == RiskLevel.HIGH
