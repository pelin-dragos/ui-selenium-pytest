from shop.pages.base import BasePage, test_id


class HomePage(BasePage):
    PRODUCT_NAME = test_id("product-name")
    PRODUCT_PRICE = test_id("product-price")
    SEARCH_BOX = test_id("search-query")
    SEARCH_BUTTON = test_id("search-submit")
    SORT = test_id("sort")

    def first_product_name(self) -> str:
        return self.text_of(self.PRODUCT_NAME)

    def first_product_price(self) -> str:
        return self.text_of(self.PRODUCT_PRICE)

    def search(self, term: str) -> None:
        self.type_into(self.SEARCH_BOX, term)
        self.click(self.SEARCH_BUTTON)

    def wait_for_only(self, name: str) -> None:
        """Wait until the list shows products with this name and nothing else.

        The full list is on the page before the answer arrives, so "the product is there"
        would pass before the search did anything.
        """

        def only(_: object) -> bool:
            names = self.texts(self.PRODUCT_NAME)
            return bool(names) and all(name in shown for shown in names)

        self.wait_until(only, f"the list is not narrowed to {name}")

    def prices(self) -> list[float]:
        return [float(text.strip().lstrip("$")) for text in self.texts(self.PRODUCT_PRICE)]

    def sort_by(self, value: str) -> None:
        self.select(self.SORT, value)

    def wait_for_prices_ascending(self) -> None:
        def ascending(_: object) -> bool:
            prices = self.prices()
            return len(prices) > 1 and prices == sorted(prices)

        self.wait_until(ascending, "the prices are not in ascending order")
