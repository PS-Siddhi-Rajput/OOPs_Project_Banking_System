"""Person, customer, and admin classes."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

from .accounts import Account
from .security import hash_password, verify_password


@dataclass
class Person(ABC):
    name: str
    phone: str
    email: str

    @abstractmethod
    def display_details(self) -> str:
        """Return formatted person details."""


@dataclass
class Customer(Person):
    customer_id: str
    account: Account
    password_hash: str

    def check_password(self, password: str) -> bool:
        return verify_password(password, self.password_hash)

    def change_password(self, old_password: str, new_password: str) -> bool:
        if not self.check_password(old_password):
            return False
        self.password_hash = hash_password(new_password)
        return True

    def display_details(self) -> str:
        status = "Frozen" if self.account.is_frozen else "Active"
        return (
            f"{self.customer_id} | {self.name} | {self.phone} | {self.email} | "
            f"{self.account.account_number} | {self.account.account_type} | "
            f"Rs. {self.account.balance:.2f} | {status}"
        )

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "customer_id": self.customer_id,
            "password_hash": self.password_hash,
            "account": self.account.to_dict(),
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Customer":
        from .accounts import Account

        return cls(
            name=data["name"],
            phone=data["phone"],
            email=data["email"],
            customer_id=data["customer_id"],
            password_hash=data["password_hash"],
            account=Account.from_dict(data["account"]),
        )


@dataclass
class Admin(Person):
    username: str
    password_hash: str

    def check_password(self, password: str) -> bool:
        return verify_password(password, self.password_hash)

    def display_details(self) -> str:
        return f"{self.name} | {self.email} | Admin user: {self.username}"

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "username": self.username,
            "password_hash": self.password_hash,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Admin":
        return cls(
            name=data["name"],
            phone=data["phone"],
            email=data["email"],
            username=data["username"],
            password_hash=data["password_hash"],
        )
