# 4. Redirect localhost inside the browser containers

## Context

The UI is built to run on localhost:4200 and to call localhost:8091. In a browser container, localhost is the container.

## Decision

Tell each browser to send those two addresses to the compose services: a host resolver rule in Chrome, a proxy auto-config script in Firefox. The UI build is not changed.

## Consequences

Pages keep their localhost origin. There is one piece of code per browser, and a new browser would need its own.
