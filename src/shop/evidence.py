"""What is kept when a test fails: where the browser was, what it showed, what it logged."""

from collections.abc import Iterator

import allure
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.remote.webdriver import WebDriver

from shop.redact import mask


def _items(driver: WebDriver) -> Iterator[tuple[str, str | bytes, allure.attachment_type]]:
    yield "url", mask(driver.current_url), allure.attachment_type.TEXT
    yield "screenshot", driver.get_screenshot_as_png(), allure.attachment_type.PNG
    yield "page source", mask(driver.page_source), allure.attachment_type.HTML
    # Only Chrome hands its console over through WebDriver; Firefox does not.
    if driver.capabilities.get("browserName") == "chrome":
        entries = driver.execute("getLog", {"type": "browser"})["value"]
        lines = "\n".join(f"{entry['level']} {entry['message']}" for entry in entries)
        yield "browser log", mask(lines), allure.attachment_type.TEXT


def attach(driver: WebDriver) -> None:
    """Attach the evidence. A dead browser must not hide the failure that is being reported."""
    try:
        for name, body, kind in _items(driver):
            allure.attach(body, name=name, attachment_type=kind)
    except WebDriverException as error:
        allure.attach(str(error), name="evidence could not be collected")
