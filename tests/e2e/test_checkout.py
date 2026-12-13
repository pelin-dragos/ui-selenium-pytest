import pytest

from shop.api import Product
from shop.data import Customer
from shop.pages.cart import CartPage
from shop.pages.checkout import CheckoutPage
from shop.pages.product import ProductPage


def reach_payment(
    product_page: ProductPage,
    cart_page: CartPage,
    checkout_page: CheckoutPage,
    customer: Customer,
    product: Product,
) -> None:
    product_page.open_product(product.id)
    product_page.add_to_cart()
    cart_page.open()
    cart_page.proceed()
    checkout_page.go_to_payment(customer.registration()["address"]["street"])


@pytest.mark.smoke
@pytest.mark.case("CHK-001", "high")
def test_signed_in_customer_buys_and_pays_on_delivery(
    signed_in: Customer,
    product: Product,
    product_page: ProductPage,
    cart_page: CartPage,
    checkout_page: CheckoutPage,
) -> None:
    reach_payment(product_page, cart_page, checkout_page, signed_in, product)

    checkout_page.pay_with("cash-on-delivery")

    assert "invoice" in checkout_page.confirm_order().lower()


@pytest.mark.case("CHK-002", "medium")
def test_no_order_without_a_payment_method(
    signed_in: Customer,
    product: Product,
    product_page: ProductPage,
    cart_page: CartPage,
    checkout_page: CheckoutPage,
) -> None:
    reach_payment(product_page, cart_page, checkout_page, signed_in, product)

    assert not checkout_page.can_finish()
