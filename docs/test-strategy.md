# Test strategy

## Purpose

Show the same UI flows as the [Playwright suite](https://github.com/pelin-dragos/ui-e2e-playwright)
written with Selenium and Page Object, and compare the two with measurements. It is deliberately
small.

## What is tested

| Case | Risk | What could go wrong |
|---|---|---|
| HOM-001 | high | The UI is served but shows no products |
| AUTH-001 | high | A customer cannot sign in |
| AUTH-002 | medium | A stored session is not recognised |
| AUTH-003 | high | A wrong password is accepted |
| AUTH-004 | medium | Signing out does not end the session |
| CAT-001 | high | Search does not narrow the list |
| CAT-003 | medium | Sorting by price does not sort |
| CART-001 | high | A product added to the cart is not there |
| CART-002 | high | Changing the quantity gives a wrong total |
| CHK-001 | high | A customer cannot buy |
| CHK-002 | medium | An order can be placed without a payment method |
| ACC-001 | high | A visitor cannot register |
| CON-001 | medium | A contact message cannot be sent |

Each case runs in Chrome and Firefox.

## What is not tested, and why

- API rules: covered by the API test project.
- Accessibility and visual regression: covered by the Playwright suite.
- Administration screens: more page objects without a new idea.
- Safari and WebKit: the Selenium project publishes no Grid image for them.
- Mobile: a separate project.

## Test data

Each test creates its own customer through the API and removes it afterwards, also when it fails.
A customer who has placed an order cannot be removed through the API; it goes with the
disposable stack. The product is chosen from the catalogue, not assumed by name.

## Levels

- Unit tests for the helpers (API client, masking, evidence, conventions), gate 90% coverage.
  Page objects and browser settings are excluded: the browser tests prove them.
- Browser tests for the flows above.

## Flaky tests

No retries. A test that fails once and passes later is investigated: read the evidence, find the
cause, repeat the test to prove the fix. See ADR 3 for the one found so far.

## Entry and exit

Entry: the stack is healthy and the Grid offers both browsers. Exit: all cases pass. A pull
request runs Chrome; `main` and the nightly run use both browsers.
