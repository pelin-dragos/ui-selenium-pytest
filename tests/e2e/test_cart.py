import pytest

from shop.api import Product
from shop.pages.cart import CartPage
from shop.pages.product import ProductPage


@pytest.mark.smoke
@pytest.mark.case("CART-001", "high")
def test_adding_a_product_puts_it_in_the_cart(
    product_page: ProductPage, cart_page: CartPage, product: Product
) -> None:
    product_page.open_product(product.id)
    product_page.add_to_cart()

    cart_page.open()

    assert product.name in cart_page.text_of(cart_page.TITLE)
    cart_page.wait_for_amounts(product.price)


@pytest.mark.case("CART-002", "high")
def test_changing_the_quantity_recalculates(
    product_page: ProductPage, cart_page: CartPage, product: Product
) -> None:
    product_page.open_product(product.id)
    product_page.add_to_cart()
    cart_page.open()
    cart_page.wait_for_amounts(product.price)

    cart_page.set_quantity(3)

    cart_page.wait_for_amounts(product.price * 3)
