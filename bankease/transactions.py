"""Transaction model."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4


@dataclass
class Transaction:
    transaction_type: str
    amount: float
    balance_after_transaction: float
    note: str = ""
    transaction_id: str = field(default_factory=lambda: uuid4().hex[:10].upper())
    timestamp: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    def display(self) -> str:
        note = f" | {self.note}" if self.note else ""
        return (
            f"{self.timestamp} | {self.transaction_id} | "
            f"{self.transaction_type:<12} | Rs. {self.amount:.2f} | "
            f"Balance: Rs. {self.balance_after_transaction:.2f}{note}"
        )

    def to_dict(self) -> dict:
        return {
            "transaction_type": self.transaction_type,
            "amount": self.amount,
            "balance_after_transaction": self.balance_after_transaction,
            "note": self.note,
            "transaction_id": self.transaction_id,
            "timestamp": self.timestamp,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Transaction":
        return cls(
            transaction_type=data["transaction_type"],
            amount=float(data["amount"]),
            balance_after_transaction=float(data["balance_after_transaction"]),
            note=data.get("note", ""),
            transaction_id=data["transaction_id"],
            timestamp=data["timestamp"],
        )
