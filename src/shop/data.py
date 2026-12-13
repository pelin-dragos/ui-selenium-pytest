"""Builders for unique, valid test data."""

import secrets
from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class Customer:
    """A customer to register. Every instance has its own e-mail and password.

    `.test` is a reserved domain, so no real mailbox is ever contacted.
    """

    email: str = field(default_factory=lambda: f"qa.{secrets.token_hex(6)}@example.test")
    # The API wants 8+ characters with mixed case, a digit and a symbol.
    password: str = field(default_factory=lambda: f"Qa-{secrets.token_hex(8)}!Z9", repr=False)
    first_name: str = "Test"
    last_name: str = "Customer"

    def registration(self) -> dict[str, Any]:
        return {
            "first_name": self.first_name,
            "last_name": self.last_name,
            "email": self.email,
            "password": self.password,
            "dob": "1990-05-05",  # the API requires an age between 18 and 75
            "address": {
                "street": "1 Test Street",
                "city": "Testville",
                "state": "TS",
                "country": "NL",
                "postal_code": "1234AB",
            },
        }
