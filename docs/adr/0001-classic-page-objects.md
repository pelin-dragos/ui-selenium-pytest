# 1. Classic Page Objects

## Context

The Playwright suite uses small components handed out by fixtures. Existing Selenium projects mostly use one class per page.

## Decision

One class per page, a base class that holds the waits, and a separate part only for the header, which is on every page. No PageFactory.

## Consequences

The style is familiar to teams with existing Selenium code. Pages grow with the flows; if one gets large, it is split into parts.
