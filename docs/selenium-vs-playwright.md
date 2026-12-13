# Selenium and Playwright on the same flows

Thirteen test cases with the same IDs, against the same application (Toolshop 2.0), in Chrome or
Chromium and Firefox, so 26 results per run. Measured on 2026-12-13.

## Read this first

The two setups differ in more than the tool, so these numbers describe these two projects and
are not a verdict on the tools:

| | This project | [Playwright project](https://github.com/pelin-dragos/ui-e2e-playwright) |
|---|---|---|
| Language | Python, pytest | TypeScript, Playwright Test |
| Browsers run | in Grid containers, headed on a virtual display | on the host, headless |
| Browser builds | Chrome 159, Firefox 162 | the builds bundled with Playwright 1.65.2 |

## Measurements

Windows 11, 32 logical processors. Both application stacks were started with a warm Docker cache
and run one at a time.

| | Selenium | Playwright |
|---|---|---|
| Suite time, 4 workers, median of 10 runs (range) | 50 s (47-54) | 26 s (26-32) |
| Suite time, 1 worker, 3 runs | 165-167 s | about 60-66 s |
| Runs with a failure, 4 workers, out of 10 | 0 | 0 |
| Starting the stack (one run each) | 76 s | 85 s |
| Lines of code in the 13 tests | 140 | 177 |
| Lines of code in page objects or components | 234 | 215 |

Line counts leave out blank lines, comments and docstrings. Fixtures and helpers are not counted,
and both page layers also hold a little that these 13 tests do not use, so read them as sizes,
not as a score.

The Selenium suite failed 2 times in its first 10 runs before the cause was fixed (see ADR 3), so
"0 out of 10" is the state after that work, not how it started.

## What differed in the work

| Topic | Selenium | Playwright |
|---|---|---|
| Waiting | Written by hand: a base page with conditions | Built into actions and assertions |
| Waiting for a request | Not available here: wait for what the page shows | `waitForResponse` |
| Disabled button | A click does nothing; the base page checks first | The click waits until enabled |
| Parallel runs | Add `pytest-xdist` and allow more sessions per Grid node | Built in |
| Evidence on failure | Screenshot, page source, Chrome console: collected by our code | Trace, video, screenshot: a setting |
| Browser in a container | Redirect `localhost` per browser (ADR 4), set the window size | Only for the visual tests |
| Date field | Set by script, keyboard entry depends on the locale | `fill` |
| Safari engine | No Grid image | WebKit included |

## When I would use which

- **Selenium** when the team already has a Selenium estate, needs a language or a browser farm
  built around WebDriver, or must drive browsers Playwright does not.
- **Playwright** for a new web suite: less code of our own for waiting and evidence, and on this
  setup a shorter run.
