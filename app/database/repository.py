"""In-memory repository used by the prototype API."""

from app.database.models import Transaction

_transactions: dict[str, Transaction] = {}
_investigations: dict[str, dict] = {}


def add_transaction(transaction: Transaction) -> None:
    _transactions[transaction.transaction_id] = transaction


def get_transactions() -> list[Transaction]:
    return list(_transactions.values())


def get_transaction(transaction_id: str) -> Transaction | None:
    return _transactions.get(transaction_id)


def add_investigation(investigation: dict) -> None:
    _investigations[investigation["transaction_id"]] = investigation


def get_investigations() -> list[dict]:
    return list(_investigations.values())


def get_investigation(transaction_id: str) -> dict | None:
    return _investigations.get(transaction_id)


def mark_investigation_reviewed(transaction_id: str) -> dict | None:
    investigation = _investigations.get(transaction_id)
    if investigation is None:
        return None

    reviewed = {
        **investigation,
        "alert": {
            **investigation.get("alert", {}),
            "status": "reviewed",
        },
    }
    _investigations[transaction_id] = reviewed
    return reviewed
