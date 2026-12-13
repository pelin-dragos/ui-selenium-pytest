"""Browser options for the Grid, including how a browser in a container reaches the application.

The UI is built to be opened at localhost:4200 and to call localhost:8091. Inside a browser
container, localhost is that container. Each browser is therefore told to send those two
addresses to the compose services `ui` and `web`. The pages keep their localhost origin, so the
application is built and behaves exactly as it does for a browser on the host.
"""

import base64

from selenium import webdriver
from selenium.webdriver.common.options import ArgOptions

BROWSERS = ("chrome", "firefox")

# Each browser opens with its own default size, and a narrow window folds the menu into a
# button, so both get the same desktop size.
WINDOW_SIZE = (1366, 900)

# Address the page uses -> compose service that answers it.
ROUTES = {"localhost:4200": "ui:80", "localhost:8091": "web:80"}


def proxy_auto_config() -> str:
    """A proxy auto-config script, the Firefox way of redirecting one host and port."""
    rules = "".join(
        f'if (url.indexOf("http://{address}/") === 0) return "PROXY {service}";'
        for address, service in ROUTES.items()
    )
    return f'function FindProxyForURL(url, host) {{ {rules} return "DIRECT"; }}'


def _chrome() -> ArgOptions:
    options = webdriver.ChromeOptions()
    rules = ", ".join(f"MAP {address} {service}" for address, service in ROUTES.items())
    options.add_argument(f"--host-resolver-rules={rules}")
    # Keep console messages so a failed test can attach them.
    options.set_capability("goog:loggingPrefs", {"browser": "ALL"})
    return options


def _firefox() -> ArgOptions:
    options = webdriver.FirefoxOptions()
    script = base64.b64encode(proxy_auto_config().encode()).decode()
    options.set_preference("network.proxy.type", 2)  # 2 = proxy auto-config
    options.set_preference("network.proxy.autoconfig_url", f"data:text/plain;base64,{script}")
    # Firefox never sends localhost to a proxy unless this is set.
    options.set_preference("network.proxy.allow_hijacking_localhost", True)
    return options


def options_for(browser: str) -> ArgOptions:
    return {"chrome": _chrome, "firefox": _firefox}[browser]()
