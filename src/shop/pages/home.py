from shop.pages.base import BasePage, test_id


class HomePage(BasePage):
    PRODUCT_NAME = test_id("product-name")
    PRODUCT_PRICE = test_id("product-price")

    def first_product_name(self) -> str:
        return self.text_of(self.PRODUCT_NAME)

    def first_product_price(self) -> str:
        return self.text_of(self.PRODUCT_PRICE)
