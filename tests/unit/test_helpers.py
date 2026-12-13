import json
from unittest.mock import MagicMock

import allure
import httpx
import pytest
from selenium.common.exceptions import WebDriverException

from shop import evidence
from shop.api import SetupError, ToolshopApi
from shop.conventions import problems
from shop.data import Customer
from shop.redact import mask


def api_answering(
    status: int, body: object, seen: list[httpx.Request] | None = None
) -> ToolshopApi:
    def handle(request: httpx.Request) -> httpx.Response:
        if seen is not None:
            seen.append(request)
        return httpx.Response(status, json=body)

    return ToolshopApi(
        httpx.Client(base_url="http://api.test", transport=httpx.MockTransport(handle))
    )


@pytest.mark.parametrize(
    "text",
    [
        '{"password": "hunter2"}',
        "Authorization: Bearer hunter2",
        '{"access_token":"hunter2"}',
    ],
)
def test_mask_hides_secrets(text: str) -> None:
    assert "hunter2" not in mask(text)


def test_mask_hides_a_bare_token_and_keeps_other_text() -> None:
    assert mask("token was eyJh.eyJi.c2ln here") == "token was *** here"


def test_every_customer_is_unique_and_hides_the_password() -> None:
    first, second = Customer(), Customer()
    assert first.email != second.email
    assert first.password != second.password
    assert first.password not in repr(first)
    assert first.registration()["email"] == first.email


def test_register_sends_the_customer_and_returns_the_id() -> None:
    seen: list[httpx.Request] = []
    customer = Customer()

    assert api_answering(201, {"id": "42"}, seen).register(customer) == "42"
    assert json.loads(seen[0].content)["email"] == customer.email


def test_token_returns_the_access_token() -> None:
    assert api_answering(200, {"access_token": "abc"}).token("a@example.test", "x") == "abc"


@pytest.mark.parametrize("status", [204, 409])
def test_delete_accepts_deleted_and_has_orders(status: int) -> None:
    api_answering(status, {}).delete_customer("42", "admin-token")


def test_unexpected_status_is_a_setup_error_without_secrets() -> None:
    with pytest.raises(SetupError, match="answered 500") as error:
        api_answering(500, {"password": "hunter2"}).delete_customer("42", "admin-token")
    assert "hunter2" not in str(error.value)


def test_conventions_accept_one_test_on_two_browsers() -> None:
    assert problems([("t1", ("AUTH-001", "high"))] * 2) == []


@pytest.mark.parametrize(
    ("cases", "message"),
    [
        ([("t1", None)], "needs"),
        ([("t1", ("auth1", "high"))], "is not like"),
        ([("t1", ("AUTH-001", "urgent"))], "risk"),
        ([("t1", ("AUTH-001", "high")), ("t2", ("AUTH-001", "low"))], "already used"),
    ],
)
def test_conventions_report_what_is_wrong(
    cases: list[tuple[str, tuple[object, ...] | None]], message: str
) -> None:
    assert message in problems(cases)[0]


@pytest.fixture
def attached(monkeypatch: pytest.MonkeyPatch) -> dict[str, object]:
    kept: dict[str, object] = {}
    monkeypatch.setattr(allure, "attach", lambda body, name, **_: kept.update({name: body}))
    return kept


def fake_driver(browser: str) -> MagicMock:
    driver = MagicMock()
    driver.capabilities = {"browserName": browser}
    driver.current_url = "http://localhost:4200/"
    driver.page_source = '<p>{"token": "hunter2"}</p>'
    driver.execute.return_value = {"value": [{"level": "SEVERE", "message": "Bearer hunter2"}]}
    return driver


def test_evidence_from_chrome_includes_the_masked_log(attached: dict[str, object]) -> None:
    evidence.attach(fake_driver("chrome"))

    assert set(attached) == {"url", "screenshot", "page source", "browser log"}
    assert "hunter2" not in f"{attached['page source']}{attached['browser log']}"


def test_evidence_from_firefox_has_no_log(attached: dict[str, object]) -> None:
    evidence.attach(fake_driver("firefox"))

    assert "browser log" not in attached


def test_a_dead_browser_does_not_hide_the_failure(attached: dict[str, object]) -> None:
    driver = fake_driver("chrome")
    driver.get_screenshot_as_png.side_effect = WebDriverException("gone")

    evidence.attach(driver)

    assert "evidence could not be collected" in attached


def test_first_buyable_product_skips_rentals_and_empty_stock() -> None:
    items = [
        {"id": "1", "name": "gone", "price": 1, "in_stock": False, "is_rental": False},
        {"id": "2", "name": "rent", "price": 2, "in_stock": True, "is_rental": True},
        {"id": "3", "name": "saw", "price": 3.5, "in_stock": True, "is_rental": False},
    ]

    assert api_answering(200, {"data": items}).first_buyable_product().name == "saw"


def test_no_buyable_product_is_a_setup_error() -> None:
    with pytest.raises(SetupError, match="No product"):
        api_answering(200, {"data": []}).first_buyable_product()


@pytest.mark.parametrize(("found", "methods"), [(True, ["GET", "DELETE"]), (False, ["GET"])])
def test_delete_by_email_deletes_only_an_exact_match(found: bool, methods: list[str]) -> None:
    seen: list[str] = []
    email = "qa.a@example.test"

    def handle(request: httpx.Request) -> httpx.Response:
        seen.append(request.method)
        if request.method == "DELETE":
            return httpx.Response(204)
        user = {"id": "7", "email": email if found else f"x{email}"}
        return httpx.Response(200, json={"data": [user]})

    client = httpx.Client(base_url="http://api.test", transport=httpx.MockTransport(handle))
    ToolshopApi(client).delete_customer_by_email(email, "admin-token")

    assert seen == methods
