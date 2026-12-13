import pytest

from shop.data import Customer
from shop.pages.header import Header
from shop.pages.login import LoginPage
from shop.pages.register import RegisterPage


@pytest.mark.smoke
@pytest.mark.case("ACC-001", "high")
def test_visitor_registers_and_can_sign_in(
    register_page: RegisterPage, login_page: LoginPage, header: Header, unregistered: Customer
) -> None:
    register_page.open()
    register_page.register(unregistered)
    login_page.wait_until(
        lambda d: d.current_url.endswith("/auth/login"), "registration did not lead to sign-in"
    )

    login_page.sign_in(unregistered.email, unregistered.password)

    assert unregistered.first_name in header.user_name()
