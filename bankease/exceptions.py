"""Custom exceptions for BankEase."""


class BankEaseError(Exception):
    """Base class for application errors."""


class InvalidAmountError(BankEaseError):
    """Raised when money input is zero or negative."""


class InsufficientBalanceError(BankEaseError):
    """Raised when an account cannot cover a withdrawal."""


class AccountNotFoundError(BankEaseError):
    """Raised when an account number is unknown."""


class DuplicateAccountError(BankEaseError):
    """Raised when an account number already exists."""


class InvalidLoginError(BankEaseError):
    """Raised when login details are incorrect."""


class FrozenAccountError(BankEaseError):
    """Raised when an operation is attempted on a frozen account."""


class TransferToSelfError(BankEaseError):
    """Raised when source and destination accounts are the same."""
