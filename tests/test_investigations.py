from fastapi.testclient import TestClient

from app.backend.api import app
from app.database import repository

client = TestClient(app)


def test_reviewed_investigation_is_removed_from_pending_count(monkeypatch):
    transaction_id = "TXN-REVIEW-TEST"
    monkeypatch.setitem(
        repository._investigations,
        transaction_id,
        {
            "transaction_id": transaction_id,
            "risk_level": "Medium",
            "alert": {
                "priority": "standard",
                "status": "pending_review",
            },
        },
    )

    response = client.post(f"/investigations/{transaction_id}/review")

    assert response.status_code == 200
    assert response.json()["alert"]["status"] == "reviewed"
    assert repository.get_investigation(transaction_id)["alert"]["status"] == "reviewed"


def test_review_unknown_investigation_returns_not_found():
    response = client.post("/investigations/UNKNOWN-REVIEW-TEST/review")

    assert response.status_code == 404
