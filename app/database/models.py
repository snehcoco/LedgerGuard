from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class TransactionType(str, Enum):
    DEBIT = "debit"
    CREDIT = "credit"
    TRANSFER = "transfer"


class RiskLevel(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class Transaction(BaseModel):
    transaction_id: str = Field(min_length=1)
    account_id: str = Field(min_length=1)
    amount: float = Field(gt=0)
    location: str = Field(min_length=1)
    timestamp: datetime | None = None
    transaction_type: TransactionType = TransactionType.DEBIT
    account_balance: float = Field(ge=0)
