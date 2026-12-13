# ui-selenium-pytest

UI tests of the [Toolshop](https://github.com/testsmith-io/practice-software-testing) demo shop
(tag 2.0, MIT) with Selenium 4, pytest and Selenium Grid. Work in progress.

Needs Docker, Git and [uv](https://docs.astral.sh/uv/).

```sh
uv run python scripts/toolshop.py up    # build and start the application and the Grid
uv run pytest                           # Chrome and Firefox
uv run pytest --browser firefox         # one browser
uv run python scripts/toolshop.py down
```
