"""Signing in and out. The case IDs are the ones of the Playwright project."""

import pytest

from shop.data import Customer
from shop.pages.header import Header
from shop.pages.home import HomePage
from shop.pages.login import LoginPage


def ends_with(page: LoginPage, path: str) -> None:
    page.wait_until(lambda d: d.current_url.endswith(path), f"the address does not end in {path}")


@pytest.mark.smoke
@pytest.mark.case("AUTH-001", "high")
def test_customer_signs_in_and_sees_their_name(
    login_page: LoginPage, header: Header, customer: Customer
) -> None:
    login_page.open()
    login_page.sign_in(customer.email, customer.password)

    ends_with(login_page, "/account")
    assert customer.first_name in header.user_name()
    assert not header.is_shown(header.SIGN_IN)


@pytest.mark.case("AUTH-002", "medium")
def test_signed_in_customer_is_recognised_without_the_form(
    signed_in: Customer, home_page: HomePage, header: Header
) -> None:
    home_page.open()

    assert signed_in.first_name in header.user_name()
    assert not header.is_shown(header.SIGN_IN)


@pytest.mark.case("AUTH-003", "high")
def test_wrong_password_is_refused(
    login_page: LoginPage, header: Header, customer: Customer
) -> None:
    login_page.open()
    login_page.sign_in(customer.email, "not-the-password")

    login_page.visible(login_page.ERROR)
    ends_with(login_page, "/auth/login")
    assert not header.is_shown(header.USER_MENU)


@pytest.mark.case("AUTH-004", "medium")
def test_signing_out_returns_to_the_signed_out_state(
    signed_in: Customer, home_page: HomePage, header: Header
) -> None:
    home_page.open()
    header.visible(header.USER_MENU)

    header.sign_out()

    header.visible(header.SIGN_IN)
    header.wait_until_gone(header.USER_MENU)
    # A reload must not bring the session back.
    home_page.driver.refresh()
    header.visible(header.SIGN_IN)
    assert not header.is_shown(header.USER_MENU)
