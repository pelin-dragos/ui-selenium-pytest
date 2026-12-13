"""Fixtures of the browser tests. The rule behind them: a test owns its data."""

from collections.abc import Iterator

import httpx
import pytest
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver

from shop import config, evidence
from shop.api import ToolshopApi
from shop.browsers import WINDOW_SIZE, options_for
from shop.data import Customer
from shop.pages.header import Header
from shop.pages.home import HomePage
from shop.pages.login import LoginPage


@pytest.fixture
def driver(browser: str, request: pytest.FixtureRequest) -> Iterator[WebDriver]:
    """A new browser session on the Grid for every test, so no state is shared."""
    session = webdriver.Remote(command_executor=config.GRID_URL, options=options_for(browser))
    try:
        session.set_window_size(*WINDOW_SIZE)
        yield session
        report = getattr(request.node, "report_call", None)
        if report is not None and report.failed:
            evidence.attach(session)
    finally:
        session.quit()


@pytest.fixture
def api() -> Iterator[ToolshopApi]:
    with httpx.Client(base_url=config.API_URL, timeout=30) as client:
        yield ToolshopApi(client)


@pytest.fixture
def customer(api: ToolshopApi) -> Iterator[Customer]:
    """A new customer, deleted afterwards even when the test fails."""
    new = Customer()
    customer_id = api.register(new)
    try:
        yield new
    finally:
        admin = api.token(config.ADMIN_EMAIL, config.ADMIN_PASSWORD)
        api.delete_customer(customer_id, admin)


@pytest.fixture
def header(driver: WebDriver) -> Header:
    return Header(driver)


@pytest.fixture
def home_page(driver: WebDriver) -> HomePage:
    return HomePage(driver)


@pytest.fixture
def login_page(driver: WebDriver) -> LoginPage:
    return LoginPage(driver)


@pytest.fixture
def signed_in(api: ToolshopApi, customer: Customer, login_page: LoginPage) -> Customer:
    """The browser starts signed in as `customer`, without using the form."""
    login_page.sign_in_with_token(api.token(customer.email, customer.password))
    return customer
