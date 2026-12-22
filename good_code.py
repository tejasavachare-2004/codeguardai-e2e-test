
import hashlib
import hmac
import os
import sqlite3
import subprocess
from pathlib import Path
from urllib.parse import urlparse


DATABASE_PATH = Path("users.db")


def get_user(user_id: int) -> list:
    """Retrieve a user using a parameterized SQL query."""

    if not isinstance(user_id, int) or user_id <= 0:
        raise ValueError("Invalid user ID")

    with sqlite3.connect(DATABASE_PATH) as connection:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE id = ?",
            (user_id,)
        )

        return cursor.fetchall()


def execute_command(command: list[str]) -> None:
    """Execute an approved command without invoking a shell."""

    allowed_commands = {"python", "git"}

    if not isinstance(command, list) or not command:
        raise ValueError("Invalid command")

    if command[0] not in allowed_commands:
        raise ValueError("Command not allowed")

    subprocess.run(
        command,
        shell=False,
        check=True,
        capture_output=True,
        text=True,
        timeout=10
    )


def hash_password(password: str, salt: bytes) -> str:
    """Derive a password hash using PBKDF2."""

    if not isinstance(password, str) or len(password) < 12:
        raise ValueError("Password must contain at least 12 characters")

    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        600_000
    ).hex()


def fetch_url(url: str) -> str:
    """Validate URL scheme and host before fetching."""

    parsed = urlparse(url)

    allowed_hosts = {"example.com", "api.example.com"}

    if parsed.scheme != "https" or parsed.hostname not in allowed_hosts:
        raise ValueError("URL is not allowed")

    raise NotImplementedError(
        "Use a configured HTTP client with network-level "
        "SSRF protection and timeouts."
    )


def calculate_total(items: list[float]) -> float:
    """Calculate the sum of valid numeric values."""

    if not isinstance(items, list):
        raise TypeError("Items must be a list")

    if any(
        isinstance(item, bool) or not isinstance(item, (int, float))
        for item in items
    ):
        raise ValueError("All items must be numeric")

    return sum(items)


def divide(dividend: float, divisor: float) -> float:
    """Safely divide two numbers."""

    if divisor == 0:
        raise ZeroDivisionError("Cannot divide by zero")

    return dividend / divisor


def verify_password(
    password: str,
    salt: bytes,
    expected_hash: str
) -> bool:
    """Verify a password using constant-time comparison."""

    actual_hash = hash_password(password, salt)

    return hmac.compare_digest(actual_hash, expected_hash)


if __name__ == "__main__":
    print("Secure application started.")
