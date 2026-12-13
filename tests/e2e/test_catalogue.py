import pytest

from shop.api import Product
from shop.pages.home import HomePage


@pytest.mark.smoke
@pytest.mark.case("CAT-001", "high")
def test_searching_for_a_product_name_narrows_the_list_to_it(
    home_page: HomePage, product: Product
) -> None:
    home_page.open()
    home_page.first_product_name()

    home_page.search(product.name)

    home_page.wait_for_only(product.name)


@pytest.mark.case("CAT-003", "medium")
def test_sorting_by_price_puts_the_cheapest_first(home_page: HomePage) -> None:
    home_page.open()
    home_page.first_product_price()
    # Without this, a list that happens to start sorted would pass with a dead sort control.
    assert home_page.prices() != sorted(home_page.prices())

    home_page.sort_by("price,asc")

    home_page.wait_for_prices_ascending()
