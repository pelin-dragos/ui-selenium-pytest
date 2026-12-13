# Contributing

`main` is protected: work on a branch and open a pull request.

```sh
uv sync
uv run pre-commit install
uv run ruff check . && uv run ruff format --check . && uv run mypy
uv run pytest tests/unit --cov
uv run python scripts/toolshop.py up
uv run pytest tests/e2e
uv run python scripts/toolshop.py down
```

A browser test carries `@pytest.mark.case("ABC-001", "high")`; collection fails without it.
It owns its data, waits for conditions (never a fixed time) and finds elements by `data-test`
where the application has one. Commit messages follow Conventional Commits.
