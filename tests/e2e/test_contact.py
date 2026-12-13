import pytest

from shop.pages.contact import ContactPage


@pytest.mark.smoke
@pytest.mark.case("CON-001", "medium")
def test_visitor_can_send_a_message(contact_page: ContactPage) -> None:
    contact_page.open()

    contact_page.send(
        "Ada",
        "Lovelace",
        "ada@example.test",
        "customer-service",
        "Hello, I would like to ask about a tool. " * 2,
    )

    contact_page.visible(contact_page.SENT)
