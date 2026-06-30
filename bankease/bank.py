"""Core bank service."""

from __future__ import annotations

from uuid import uuid4

from .accounts import Account, CurrentAccount, SavingsAccount
from .exceptions import (
    AccountNotFoundError,
    DuplicateAccountError,
    InvalidAmountError,
    InvalidLoginError,
    FrozenAccountError,
    TransferToSelfError,
)
from .people import Admin, Customer
from .security import hash_password
from .storage import FileManager
from .transactions import Transaction


class Bank:
    def __init__(self, name: str = "BankEase", storage: FileManager | None = None) -> None:
        self.name = name
        self.storage = storage or FileManager()
        self.customers: dict[str, Customer] = {}
        self.admin = Admin(
            name="BankEase Administrator",
            phone="0000000000",
            email="admin@bankease.local",
            username="admin",
            password_hash=hash_password("admin123"),
        )
        self.load()

    def register_customer(
        self,
        name: str,
        phone: str,
        email: str,
        password: str,
        account_type: str,
        opening_balance: float,
    ) -> Customer:
        if opening_balance < 0:
            raise InvalidAmountError("Opening balance cannot be negative.")
        account_number = self._generate_account_number()
        account = self._create_account(account_type, account_number)
        customer = Customer(
            name=name,
            phone=phone,
            email=email,
            customer_id=f"CUST{uuid4().hex[:6].upper()}",
            password_hash=hash_password(password),
            account=account,
        )
        if account.account_number in self.customers:
            raise DuplicateAccountError("Account number already exists.")
        if opening_balance > 0:
            account.deposit(opening_balance, "Opening balance")
        self.customers[account.account_number] = customer
        self.save()
        return customer

    def customer_login(self, account_number: str, password: str) -> Customer:
        customer = self.find_customer(account_number)
        if not customer.check_password(password):
            raise InvalidLoginError("Invalid account number or password.")
        return customer

    def admin_login(self, username: str, password: str) -> Admin:
        if username != self.admin.username or not self.admin.check_password(password):
            raise InvalidLoginError("Invalid admin username or password.")
        return self.admin

    def find_customer(self, account_number: str) -> Customer:
        try:
            return self.customers[account_number]
        except KeyError as exc:
            raise AccountNotFoundError("Account not found.") from exc

    def transfer(self, sender_account_number: str, receiver_account_number: str, amount: float) -> None:
        if sender_account_number == receiver_account_number:
            raise TransferToSelfError("Cannot transfer to the same account.")
        sender = self.find_customer(sender_account_number)
        receiver = self.find_customer(receiver_account_number)
        if receiver.account.is_frozen:
            raise FrozenAccountError("Receiver account is frozen.")
        sender.account.transfer_out(amount, receiver_account_number)
        receiver.account.receive_transfer(amount, sender_account_number)
        self.save()

    def delete_customer(self, account_number: str) -> None:
        self.find_customer(account_number)
        del self.customers[account_number]
        self.save()

    def freeze_account(self, account_number: str, frozen: bool = True) -> None:
        customer = self.find_customer(account_number)
        customer.account.is_frozen = frozen
        self.save()

    def close_account(self, account_number: str, password: str) -> None:
        customer = self.customer_login(account_number, password)
        del self.customers[customer.account.account_number]
        self.save()

    def all_transactions(self) -> list[Transaction]:
        transactions: list[Transaction] = []
        for customer in self.customers.values():
            transactions.extend(customer.account.transactions)
        return sorted(transactions, key=lambda transaction: transaction.timestamp)

    def total_balance(self) -> float:
        return sum(customer.account.balance for customer in self.customers.values())

    def save(self) -> None:
        self.storage.save(
            {
                "name": self.name,
                "admin": self.admin.to_dict(),
                "customers": [customer.to_dict() for customer in self.customers.values()],
            }
        )

    def load(self) -> None:
        data = self.storage.load()
        if not data:
            return
        self.name = data.get("name", self.name)
        self.admin = Admin.from_dict(data["admin"])
        self.customers = {
            customer.account.account_number: customer
            for customer in (Customer.from_dict(item) for item in data.get("customers", []))
        }

    def _generate_account_number(self) -> str:
        while True:
            account_number = "BE" + uuid4().hex[:8].upper()
            if account_number not in self.customers:
                return account_number

    def _create_account(self, account_type: str, account_number: str) -> Account:
        normalized = account_type.strip().lower()
        if normalized.startswith("s"):
            return SavingsAccount(account_number=account_number, balance=0.0)
        if normalized.startswith("c"):
            return CurrentAccount(account_number=account_number, balance=0.0)
        raise ValueError("Account type must be Savings or Current.")
