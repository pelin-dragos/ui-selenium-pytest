"""What every page object shares: finding by `data-test` and waiting explicitly.

The implicit wait stays at zero. Mixing implicit and explicit waits makes timeouts add up in
ways that are hard to predict, so every wait in the suite is one of these.
"""

from collections.abc import Callable
from typing import TypeVar

from selenium.common.exceptions import (
    ElementClickInterceptedException,
    NoSuchElementException,
    StaleElementReferenceException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait

from shop.config import UI_URL

TIMEOUT_SECONDS = 15.0
T = TypeVar("T")
Locator = tuple[str, str]


def test_id(value: str) -> Locator:
    return (By.CSS_SELECTOR, f"[data-test='{value}']")


class BasePage:
    path = "/"

    def __init__(self, driver: WebDriver, timeout: float = TIMEOUT_SECONDS) -> None:
        self.driver = driver
        self.timeout = timeout

    def open(self) -> None:
        self.driver.get(f"{UI_URL}{self.path}")

    def wait_until(self, condition: Callable[[WebDriver], T], message: str) -> T:
        """Poll until `condition` is truthy.

        Angular redraws parts of the page, so an element found a moment ago may be gone
        ("stale") or not there yet. Both mean "ask again", not "fail".
        """
        wait = WebDriverWait(
            self.driver,
            self.timeout,
            ignored_exceptions=(
                NoSuchElementException,
                StaleElementReferenceException,
                ElementClickInterceptedException,
            ),
        )
        return wait.until(condition, message)

    def visible(self, locator: Locator) -> WebElement:
        def find(driver: WebDriver) -> WebElement | None:
            element = driver.find_element(*locator)
            return element if element.is_displayed() else None

        element = self.wait_until(find, f"{locator[1]} did not become visible")
        assert element is not None  # noqa: S101 - `until` only returns a truthy value
        return element

    def is_shown(self, locator: Locator) -> bool:
        """Whether it is visible right now, without waiting."""
        return any(element.is_displayed() for element in self.driver.find_elements(*locator))

    def wait_until_gone(self, locator: Locator) -> None:
        self.wait_until(lambda _: not self.is_shown(locator), f"{locator[1]} is still visible")

    def text_of(self, locator: Locator) -> str:
        return self.wait_until(
            lambda driver: driver.find_element(*locator).text, f"{locator[1]} has no text"
        )

    def click(self, locator: Locator) -> None:
        def attempt(driver: WebDriver) -> bool:
            driver.find_element(*locator).click()
            return True

        self.wait_until(attempt, f"{locator[1]} could not be clicked")

    def type_into(self, locator: Locator, value: str) -> None:
        element = self.visible(locator)
        element.clear()
        element.send_keys(value)
