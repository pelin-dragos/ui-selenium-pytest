"""Steps 2 to 4 of the checkout, for a signed-in customer with a saved address.

The address is not typed: the application fetches the saved one and writes it into the form, and
a late answer can overwrite typed text. Waiting for the saved street avoids that race.
"""

from selenium.webdriver.common.by import By

from shop.pages.base import BasePage, test_id


class CheckoutPage(BasePage):
    FROM_SIGN_IN = test_id("proceed-2")
    FROM_ADDRESS = test_id("proceed-3")
    STREET = test_id("street")
    PAYMENT_METHOD = test_id("payment-method")
    FINISH = test_id("finish")
    PAID = test_id("payment-success-message")
    CONFIRMATION = (By.ID, "order-confirmation")

    def go_to_payment(self, street: str) -> None:
        self.click(self.FROM_SIGN_IN)
        self.wait_until(
            lambda d: d.find_element(*self.STREET).get_attribute("value") == street,
            "the saved address did not arrive",
        )
        self.click(self.FROM_ADDRESS)

    def pay_with(self, method: str) -> None:
        self.select(self.PAYMENT_METHOD, method)
        self.click(self.FINISH)

    def confirm_order(self) -> str:
        """The second press of the same button turns the accepted payment into an order."""
        self.visible(self.PAID)
        self.click(self.FINISH)
        return self.text_of(self.CONFIRMATION)

    def can_finish(self) -> bool:
        return self.visible(self.FINISH).is_enabled()
