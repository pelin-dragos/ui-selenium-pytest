# Metrics

Measured on 2026-12-13. "Local" is Windows 11 with 32 logical processors.

| Metric | Value | Source |
|---|---|---|
| Browser results per run | 26 (13 cases, 2 browsers) | suite |
| Cases by risk | 8 high, 5 medium | test markers |
| Unit tests of the helpers | 22, 95% coverage, gate 90% | `pytest tests/unit --cov` |
| Suite time, local, 4 workers | 50 s median of 10 runs | [comparison](selenium-vs-playwright.md) |
| Suite time, local, 1 worker | 165-167 s, 3 runs | same |
| Speed-up from 4 workers | about 3.3 times | the two rows above |
| Suite time on GitHub | 71 s, first run on `main` | CI log |
| Browser job on GitHub, with startup | 5 min 22 s | same run |
| Flaky tests found | 1, fixed at its cause | ADR 3 |
| Failed runs after the fix | 0 of 10 | repeated runs |
