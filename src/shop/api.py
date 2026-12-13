"""A thin client for the Toolshop API, used only to prepare and clean up test data.

It is not a place to test the API (project 1 does that). It insists on the status it relies on,
so a broken setup is never mistaken for a failed UI test.
"""

from dataclasses import dataclass
from typing import Any

import httpx

from shop.data import Customer
from shop.redact import mask


class SetupError(Exception):
    """The API did not do what a test needs before it can start or clean up."""


@dataclass(frozen=True)
class Product:
    id: str
    name: str
    price: float


class ToolshopApi:
    def __init__(self, client: httpx.Client) -> None:
        self._client = client

    def _send(self, method: str, path: str, expected: set[int], **kwargs: Any) -> httpx.Response:
        response = self._client.request(method, path, **kwargs)
        if response.status_code not in expected:
            raise SetupError(
                f"{method} {path} answered {response.status_code}, expected {sorted(expected)}. "
                f"Body: {mask(response.text)[:300]}"
            )
        return response

    def register(self, customer: Customer) -> str:
        """Register the customer and return the ID."""
        response = self._send("POST", "/users/register", {201}, json=customer.registration())
        return str(response.json()["id"])

    def token(self, email: str, password: str) -> str:
        response = self._send(
            "POST", "/users/login", {200}, json={"email": email, "password": password}
        )
        return str(response.json()["access_token"])

    def delete_customer(self, customer_id: str, admin_token: str) -> None:
        """Delete a customer. A 409 is accepted: a customer with orders cannot be deleted
        through the API, and goes away with the disposable stack."""
        headers = {"Authorization": f"Bearer {admin_token}"}
        self._send("DELETE", f"/users/{customer_id}", {204, 409}, headers=headers)

    def delete_customer_by_email(self, email: str, admin_token: str) -> None:
        """For an account the application created through its own form. No match, no action."""
        headers = {"Authorization": f"Bearer {admin_token}"}
        found = self._send("GET", "/users/search", {200}, params={"q": email}, headers=headers)
        for user in found.json()["data"]:
            if user["email"] == email:
                self.delete_customer(str(user["id"]), admin_token)

    def first_buyable_product(self) -> Product:
        """A product in stock and not a rental, so a test does not assume one by name."""
        response = self._send("GET", "/products", {200}, params={"page": 1})
        for item in response.json()["data"]:
            if item["in_stock"] and not item["is_rental"]:
                return Product(str(item["id"]), item["name"], float(item["price"]))
        raise SetupError("No product in stock on the first page: the test data is missing.")
