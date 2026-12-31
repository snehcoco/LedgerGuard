from app.database.models import RiskLevel

RULE_SCORES = {
    "high_value": 35,
    "unusual_time": 20,
    "low_remaining_balance": 25,
    "unusual_location": 20,
    "frequent_transactions": 30,
}


def assess_risk(triggered_rules: list[dict]) -> tuple[int, RiskLevel]:
    score = min(
        100,
        sum(RULE_SCORES.get(rule["rule"], 0) for rule in triggered_rules),
    )
    if score >= 70:
        level = RiskLevel.HIGH
    elif score >= 35:
        level = RiskLevel.MEDIUM
    else:
        level = RiskLevel.LOW
    return score, level
