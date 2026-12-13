# ui-selenium-pytest

UI tests of the [Toolshop](https://github.com/testsmith-io/practice-software-testing) demo shop
(tag 2.0, MIT) with Selenium 4, pytest and Selenium Grid. It runs the same
flows as the [Playwright suite](https://github.com/pelin-dragos/ui-e2e-playwright) and
[compares the two with measurements](docs/selenium-vs-playwright.md).

[![CI](https://github.com/pelin-dragos/ui-selenium-pytest/actions/workflows/ci.yml/badge.svg)](https://github.com/pelin-dragos/ui-selenium-pytest/actions/workflows/ci.yml)
[Latest Allure report](https://pelin-dragos.github.io/ui-selenium-pytest/)

Needs Docker, Git and [uv](https://docs.astral.sh/uv/).

```sh
uv run python scripts/toolshop.py up    # build and start the application and the Grid
uv run pytest                           # Chrome and Firefox, four tests at a time (add -n 0 for one)
uv run pytest --browser firefox         # one browser
uv run pytest tests/unit --cov          # the helpers, no Docker needed
uv run python scripts/toolshop.py down
```

A failed browser test attaches the address, a screenshot, the page source and, in Chrome, the
console log to the Allure results in `allure-results/`.

## What it tests, and what it does not

Sign-in and sign-out, search, sorting, cart, checkout, registration and the contact form, in
Chrome and Firefox. It does not test API rules, accessibility, visual appearance, administration,
Safari or mobile; the reasons are in the [test strategy](docs/test-strategy.md).

## Reading the report

Open the [latest report](https://pelin-dragos.github.io/ui-selenium-pytest/). Each result shows
its browser. For a failed test, open its tear-down: the address, a screenshot, the page source and
(Chrome) the console log are attached there.

## Layout

| Path | What is there |
|---|---|
| `src/shop/pages/` | Page objects; `base.py` holds every wait |
| `src/shop/` | API client for test data, evidence, masking, browser settings |
| `tests/e2e/` | Browser tests and their fixtures |
| `tests/unit/` | Tests of the helpers |
| `docker/`, `scripts/` | The application and the Grid |

## More

[Test strategy](docs/test-strategy.md) · [Metrics](docs/metrics.md) ·
[Comparison](docs/selenium-vs-playwright.md) · [Decisions](docs/adr) ·
[Contributing](CONTRIBUTING.md) · MIT licence (this code; Toolshop is cloned at run time)
