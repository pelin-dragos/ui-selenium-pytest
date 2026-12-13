# 3. Type over a value instead of clear()

## Context

The quantity test failed in 2 of the first 10 runs. `clear()` fires a change event on the empty field, the application saves that as quantity 1, and the request races with the one for the new quantity.

## Decision

Select the old value with the keyboard and type over it.

## Consequences

One change event, one request. After the change, 25 runs of the test file and the suite showed no failure. Fields without save-on-change can still use `clear()`.
