from collections.abc import Generator

import pytest

from shop.browsers import BROWSERS
from shop.conventions import problems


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


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    cases = []
    for item in items:
        if "e2e" in item.path.parts:
            marker = item.get_closest_marker("case")
            name = item.nodeid.split("[")[0]
            cases.append((name, marker.args if marker else None))
    if found := problems(cases):
        raise pytest.UsageError("Test conventions:\n  " + "\n  ".join(found))


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(
    item: pytest.Item,
) -> Generator[None, pytest.TestReport, pytest.TestReport]:
    """Remember each phase's result on the test, so fixtures can see whether it failed."""
    report = yield
    setattr(item, f"report_{report.when}", report)
    return report
