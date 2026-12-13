"""Settings read from the environment; the defaults describe the local, disposable stack."""

import os

UI_URL = os.environ.get("TOOLSHOP_UI_URL", "http://localhost:4200").rstrip("/")
GRID_URL = os.environ.get("GRID_URL", "http://localhost:4444").rstrip("/")
