"""Manage the Toolshop application under test and the Selenium Grid.

Usage: python scripts/toolshop.py {fetch|up|reset|down}

    fetch  clone the upstream sources at the pinned tag into .toolshop/
    up     fetch, build, install PHP dependencies, start the stack, seed the database
    reset  drop and re-seed the database
    down   stop the stack and remove its volumes

The version is pinned twice on purpose (tag and commit): the commit check fails loudly
if the tag is ever moved upstream.
"""

import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLONE_DIR = ROOT / ".toolshop"
COMPOSE_FILE = ROOT / "docker" / "compose.yml"

REPO_URL = "https://github.com/testsmith-io/practice-software-testing.git"
TAG = "2.0"  # last upstream release published under the MIT license
COMMIT = "fbe6d4165262001eccec0a39d08c3567fa154192"

API_READY_URL = "http://localhost:8091/products"
UI_READY_URL = "http://localhost:4200/"
GRID_STATUS_URL = "http://localhost:4444/status"
BROWSERS = {"chrome", "firefox"}
READY_TIMEOUT_SECONDS = 240


def run(*command: str) -> None:
    subprocess.run(command, check=True)


def compose(*args: str) -> None:
    run("docker", "compose", "-f", str(COMPOSE_FILE), *args)


def fetch() -> None:
    if not CLONE_DIR.exists():
        run("git", "clone", "--depth", "1", "--branch", TAG, REPO_URL, str(CLONE_DIR))
    head = subprocess.run(
        ["git", "-C", str(CLONE_DIR), "rev-parse", "HEAD"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    if head != COMMIT:
        sys.exit(f"Unexpected commit in {CLONE_DIR}: {head} (expected {COMMIT}). Remove it.")


def reset() -> None:
    """Drop and re-seed the database, then empty the application cache.

    Toolshop caches product listings in files under the cloned sources, which outlive
    `down --volumes`; without clearing them, old IDs shadow a freshly seeded database.
    """
    artisan = ("exec", "-T", "laravel-api", "php", "artisan")
    compose(*artisan, "migrate:fresh", "--seed", "--force")
    compose(*artisan, "cache:clear")


def grid_has_all_browsers(body: bytes) -> bool:
    """True when the Grid is ready and has a node for every browser we test."""
    status = json.loads(body)["value"]
    offered = {
        slot["stereotype"]["browserName"] for node in status["nodes"] for slot in node["slots"]
    }
    return bool(status["ready"]) and offered >= BROWSERS


def wait_until_ready(name: str, url: str) -> None:
    deadline = time.monotonic() + READY_TIMEOUT_SECONDS
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=5) as response:  # noqa: S310
                if url != GRID_STATUS_URL or grid_has_all_browsers(response.read()):
                    print(f"{name} is ready.")
                    return
        except OSError:
            pass  # not up yet
        time.sleep(2)
    sys.exit(f"{name} did not become ready within {READY_TIMEOUT_SECONDS} s.")


def up() -> None:
    fetch()
    compose("build")
    compose("--profile", "setup", "run", "--rm", "composer")
    compose("up", "-d", "--wait")
    reset()
    wait_until_ready("Toolshop API", API_READY_URL)
    wait_until_ready("Toolshop UI", UI_READY_URL)
    wait_until_ready("Selenium Grid", GRID_STATUS_URL)


def down() -> None:
    compose("down", "--volumes", "--remove-orphans")


COMMANDS = {"fetch": fetch, "up": up, "reset": reset, "down": down}

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in COMMANDS:
        sys.exit("Usage: python scripts/toolshop.py {fetch|up|reset|down}")
    COMMANDS[sys.argv[1]]()
