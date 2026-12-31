from app.agents.decision_agent import recommend_action
from app.agents.investigation_agent import prepare_investigation
from app.agents.research_agent import research_fraud_indicators
from app.agents.transaction_agent import analyze_transaction
from app.database.models import RiskLevel, Transaction


def run_investigation(
    transaction: Transaction,
    triggered_rules: list[dict],
    risk_level: RiskLevel,
) -> dict:
    evidence = analyze_transaction(transaction, triggered_rules)
    query = " ".join(rule["description"] for rule in triggered_rules) or "low risk monitoring"
    research = research_fraud_indicators(query)
    report = prepare_investigation(evidence, research)
    report["decision"] = recommend_action(risk_level)
    return report
