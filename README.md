# ui-selenium-pytest

UI tests of the [Toolshop](https://github.com/testsmith-io/practice-software-testing) demo shop
(tag 2.0, MIT) with Selenium 4, pytest and Selenium Grid. Work in progress.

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
