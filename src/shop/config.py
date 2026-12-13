"""Settings read from the environment; the defaults describe the local, disposable stack.

The administrator is the account Toolshop seeds in its own database, with the credentials its
public documentation lists. It exists only inside that stack.
"""

import os

UI_URL = os.environ.get("TOOLSHOP_UI_URL", "http://localhost:4200").rstrip("/")
API_URL = os.environ.get("TOOLSHOP_API_URL", "http://localhost:8091").rstrip("/")
GRID_URL = os.environ.get("GRID_URL", "http://localhost:4444").rstrip("/")
ADMIN_EMAIL = os.environ.get("TOOLSHOP_ADMIN_EMAIL", "admin@practicesoftwaretesting.com")
ADMIN_PASSWORD = os.environ.get("TOOLSHOP_ADMIN_PASSWORD", "welcome01")
