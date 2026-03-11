import os
import re
import sys
from pathlib import Path

# Add project root to path so "from pages import ..." works regardless of cwd
_project_root = Path(__file__).resolve().parent.parent
if str(_project_root) not in sys.path:
    sys.path.insert(0, str(_project_root))

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page

# Load .env from project root (parent of tests/), regardless of cwd
_env_path = _project_root / ".env"
load_dotenv(dotenv_path=_env_path)


def _get_base_url() -> str:
    base_url = os.getenv("BASE_URL")
    if not base_url:
        raise ValueError(
            "BASE_URL is not set. Check your .env file and that it is loaded from the project root."
        )
    return base_url.rstrip("/")


@pytest.fixture(scope="session")
def base_url() -> str:
    """Application base URL from .env. Session-scoped so it works with any fixture scope."""
    return _get_base_url()


@pytest.fixture(scope="function", autouse=True)
def before_each_after_each(page: Page, base_url: str):
    """Navigate to base URL before each test. Fresh page per test."""
    page.goto(base_url, timeout=60_000)
    yield


@pytest.fixture(scope="function")
def logged_in_page(page: Page, base_url: str):
    """Page already logged in as admin. Use for tests that need an authenticated session."""
    from pages import LoginPage

    username = os.getenv("HRMADMIN_USERNAME")
    password = os.getenv("HRMADMIN_PASSWORD")
    if not username or not password:
        raise ValueError("HRMADMIN_USERNAME and HRMADMIN_PASSWORD must be set in .env")
    login_page = LoginPage(page, base_url)
    login_page.login(username, password)
    page.wait_for_url(re.compile(r"dashboard"), timeout=15_000)
    yield page
