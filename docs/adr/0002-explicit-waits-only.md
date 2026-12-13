# 2. Explicit waits only

## Context

Mixing implicit and explicit waits makes timeouts add up unpredictably. Selenium cannot wait for a network response the way Playwright can.

## Decision

The implicit wait stays at zero. Every wait is a condition on what the page shows, in the base page. `time.sleep` is rejected by the linter.

## Consequences

Each condition must be false before the action it follows, otherwise the test passes without proving anything. Stale elements are simply looked up again.
