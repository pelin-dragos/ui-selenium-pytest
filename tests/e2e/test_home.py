import pytest

from shop.pages.home import HomePage


@pytest.mark.smoke
@pytest.mark.case("HOM-001", "high")
def test_home_page_lists_products_with_name_and_price(home_page: HomePage) -> None:
    """The UI is served, it reaches the API and the API has data."""
    home_page.open()

    assert home_page.first_product_name()
    assert "$" in home_page.first_product_price()
