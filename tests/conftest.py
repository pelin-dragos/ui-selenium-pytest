from collections.abc import Iterator

import pytest
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver

from shop.browsers import BROWSERS, options_for
from shop.config import GRID_URL


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--browser",
        action="append",
        choices=BROWSERS,
        help="Browser to run on; repeat for several. Default: all.",
    )


def pytest_generate_tests(metafunc: pytest.Metafunc) -> None:
    if "browser" in metafunc.fixturenames:
        chosen = metafunc.config.getoption("browser") or BROWSERS
        metafunc.parametrize("browser", chosen)


@pytest.fixture
def driver(browser: str) -> Iterator[WebDriver]:
    """A new browser session on the Grid for every test, so no state is shared."""
    session = webdriver.Remote(command_executor=GRID_URL, options=options_for(browser))
    try:
        yield session
    finally:
        session.quit()
