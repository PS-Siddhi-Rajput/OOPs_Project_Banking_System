"""Account hierarchy for BankEase."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field

from .exceptions import FrozenAccountError, InsufficientBalanceError, InvalidAmountError
from .transactions import Transaction


def _validate_amount(amount: float) -> None:
    if amount <= 0:
        raise InvalidAmountError("Amount must be greater than zero.")


@dataclass
class Account(ABC):
    account_number: str
    balance: float = 0.0
    is_frozen: bool = False
    transactions: list[Transaction] = field(default_factory=list)

    @property
    @abstractmethod
    def account_type(self) -> str:
        """Return the account type name."""

    def deposit(self, amount: float, note: str = "") -> Transaction:
        self._ensure_active()
        _validate_amount(amount)
        self.balance += amount
        return self._record("Deposit", amount, note)

    @abstractmethod
    def withdraw(self, amount: float, note: str = "") -> Transaction:
        """Withdraw money from the account."""

    def transfer_out(self, amount: float, receiver_account_number: str) -> Transaction:
        return self.withdraw(amount, f"Transfer to {receiver_account_number}")

    def receive_transfer(self, amount: float, sender_account_number: str) -> Transaction:
        return self.deposit(amount, f"Transfer from {sender_account_number}")

    def get_balance(self) -> float:
        return self.balance

    @abstractmethod
    def calculate_interest(self) -> float:
        """Return interest for the current balance."""

    def _ensure_active(self) -> None:
        if self.is_frozen:
            raise FrozenAccountError("This account is frozen.")

    def _record(self, transaction_type: str, amount: float, note: str = "") -> Transaction:
        transaction = Transaction(transaction_type, amount, self.balance, note)
        self.transactions.append(transaction)
        return transaction

    def to_dict(self) -> dict:
        return {
            "account_number": self.account_number,
            "account_type": self.account_type,
            "balance": self.balance,
            "is_frozen": self.is_frozen,
            "transactions": [transaction.to_dict() for transaction in self.transactions],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Account":
        account_type = data["account_type"]
        account_class = SavingsAccount if account_type == "Savings" else CurrentAccount
        account = account_class(
            account_number=data["account_number"],
            balance=float(data["balance"]),
            is_frozen=bool(data.get("is_frozen", False)),
        )
        account.transactions = [
            Transaction.from_dict(item) for item in data.get("transactions", [])
        ]
        return account


@dataclass
class SavingsAccount(Account):
    withdrawal_limit: float = 50000.0
    interest_rate: float = 0.04

    @property
    def account_type(self) -> str:
        return "Savings"

    def withdraw(self, amount: float, note: str = "") -> Transaction:
        self._ensure_active()
        _validate_amount(amount)
        if amount > self.withdrawal_limit:
            raise InsufficientBalanceError(
                f"Savings withdrawal limit is Rs. {self.withdrawal_limit:.2f}."
            )
        if amount > self.balance:
            raise InsufficientBalanceError("Insufficient balance.")
        self.balance -= amount
        return self._record("Withdraw", amount, note)

    def calculate_interest(self) -> float:
        return self.balance * self.interest_rate


@dataclass
class CurrentAccount(Account):
    overdraft_limit: float = 25000.0

    @property
    def account_type(self) -> str:
        return "Current"

    def withdraw(self, amount: float, note: str = "") -> Transaction:
        self._ensure_active()
        _validate_amount(amount)
        if self.balance - amount < -self.overdraft_limit:
            raise InsufficientBalanceError(
                f"Overdraft limit is Rs. {self.overdraft_limit:.2f}."
            )
        self.balance -= amount
        return self._record("Withdraw", amount, note)

    def calculate_interest(self) -> float:
        return 0.0
