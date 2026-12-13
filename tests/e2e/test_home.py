import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait

from shop.config import UI_URL


@pytest.mark.smoke
def test_home_page_lists_products_with_name_and_price(driver: WebDriver) -> None:
    """HOM-001 (high): the UI is served, it reaches the API and the API has data."""
    driver.get(f"{UI_URL}/")

    wait = WebDriverWait(driver, 15)
    name = wait.until(
        ec.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='product-name']"))
    )
    price = driver.find_element(By.CSS_SELECTOR, "[data-test='product-price']")

    assert name.text
    assert "$" in price.text
