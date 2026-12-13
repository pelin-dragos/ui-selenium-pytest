"""The first step of the checkout page: the lines and the total."""

from selenium.webdriver.common.keys import Keys

from shop.pages.base import BasePage, test_id


class CartPage(BasePage):
    path = "/checkout"

    TITLE = test_id("product-title")
    QUANTITY = test_id("product-quantity")
    LINE_PRICE = test_id("line-price")
    TOTAL = test_id("cart-total")
    PROCEED = test_id("proceed-1")

    def set_quantity(self, quantity: int) -> None:
        """Type the quantity over the old one and leave the field, which saves it.

        Not `clear()`: emptying the field is a change of its own, which the application saves as
        1. That request then races with the one for the new quantity, and sometimes wins.
        """
        field = self.visible(self.QUANTITY)
        field.send_keys(Keys.CONTROL, "a")
        field.send_keys(str(quantity), Keys.TAB)

    def wait_for_amounts(self, amount: float) -> None:
        """Wait until the line and the total both show this amount."""
        text = f"{amount:.2f}"

        def shown(_: object) -> bool:
            return all(
                any(text in value for value in self.texts(locator))
                for locator in (self.LINE_PRICE, self.TOTAL)
            )

        self.wait_until(shown, f"the line and the total do not show {text}")

    def proceed(self) -> None:
        self.click(self.PROCEED)
