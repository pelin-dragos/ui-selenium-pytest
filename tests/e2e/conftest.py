"""Fixtures of the browser tests. The rule behind them: a test owns its data."""

from collections.abc import Iterator

import httpx
import pytest
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver

from shop import config, evidence
from shop.api import Product, ToolshopApi
from shop.browsers import WINDOW_SIZE, options_for
from shop.data import Customer
from shop.pages.cart import CartPage
from shop.pages.checkout import CheckoutPage
from shop.pages.contact import ContactPage
from shop.pages.header import Header
from shop.pages.home import HomePage
from shop.pages.login import LoginPage
from shop.pages.product import ProductPage
from shop.pages.register import RegisterPage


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


def admin_token(api: ToolshopApi) -> str:
    return api.token(config.ADMIN_EMAIL, config.ADMIN_PASSWORD)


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
        api.delete_customer(customer_id, admin_token(api))


@pytest.fixture
def unregistered(api: ToolshopApi) -> Iterator[Customer]:
    """A customer the test registers through the form; removed afterwards if it got that far."""
    new = Customer(first_name="Grace", last_name="Hopper")
    try:
        yield new
    finally:
        api.delete_customer_by_email(new.email, admin_token(api))


@pytest.fixture
def product(api: ToolshopApi) -> Product:
    return api.first_buyable_product()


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


@pytest.fixture
def cart_page(driver: WebDriver) -> CartPage:
    return CartPage(driver)


@pytest.fixture
def checkout_page(driver: WebDriver) -> CheckoutPage:
    return CheckoutPage(driver)


@pytest.fixture
def contact_page(driver: WebDriver) -> ContactPage:
    return ContactPage(driver)


@pytest.fixture
def product_page(driver: WebDriver) -> ProductPage:
    return ProductPage(driver)


@pytest.fixture
def register_page(driver: WebDriver) -> RegisterPage:
    return RegisterPage(driver)
