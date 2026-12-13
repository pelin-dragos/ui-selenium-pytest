from shop.config import UI_URL
from shop.pages.base import BasePage, test_id


class ProductPage(BasePage):
    ADD_TO_CART = test_id("add-to-cart")
    CART_COUNT = test_id("cart-quantity")

    def open_product(self, product_id: str) -> None:
        self.driver.get(f"{UI_URL}/product/{product_id}")

    def add_to_cart(self) -> None:
        """Add and wait for the badge, which appears once the application has stored the item.
        Leaving the page before that gives an empty cart."""
        self.click(self.ADD_TO_CART)
        self.wait_until(
            lambda _: self.texts(self.CART_COUNT) == ["1"], "the cart count did not become 1"
        )
