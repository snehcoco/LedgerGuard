from fastapi import APIRouter
from fastapi import HTTPException

from app.database.repository import get_investigation, get_investigations

router = APIRouter(prefix="/investigations", tags=["investigations"])


@router.get("")
def list_investigations() -> list[dict]:
    return get_investigations()


@router.get("/{transaction_id}")
def get_investigation_details(transaction_id: str) -> dict:
    investigation = get_investigation(transaction_id)
    if investigation is None:
        raise HTTPException(status_code=404, detail="Investigation not found")
    return investigation
