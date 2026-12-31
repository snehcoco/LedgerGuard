from datetime import datetime

from app.agents.workflow import run_investigation
from app.database.models import RiskLevel, Transaction


def test_investigation_workflow_returns_report():
    transaction = Transaction(
        transaction_id="TX-2",
        account_id="ACC-2",
        amount=60000,
        location="London",
        timestamp=datetime(2026, 1, 10, 14, 0),
        account_balance=100000,
    )

    report = run_investigation(
        transaction,
        [{"rule": "high_value", "description": "High transaction amount"}],
        RiskLevel.MEDIUM,
    )

    assert report["transaction_evidence"]["transaction_id"] == "TX-2"
    assert report["decision"]["action"] == "secondary_verification"
