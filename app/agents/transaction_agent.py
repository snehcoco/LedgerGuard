from app.database.models import Transaction


def analyze_transaction(transaction: Transaction, triggered_rules: list[dict]) -> dict:
    return {
        "transaction_id": transaction.transaction_id,
        "account_id": transaction.account_id,
        "evidence": triggered_rules,
    }
