"""Password hashing helpers."""

from __future__ import annotations

import hashlib
import hmac
import os


def hash_password(password: str, salt: str | None = None) -> str:
    """Return a PBKDF2 password hash stored as salt:hash."""
    if salt is None:
        salt = os.urandom(16).hex()
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        120_000,
    ).hex()
    return f"{salt}:{digest}"


def verify_password(password: str, stored_hash: str) -> bool:
    """Compare a plain password with a stored salt:hash value."""
    try:
        salt, expected = stored_hash.split(":", 1)
    except ValueError:
        return False
    actual = hash_password(password, salt).split(":", 1)[1]
    return hmac.compare_digest(actual, expected)
