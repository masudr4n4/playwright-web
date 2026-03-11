import pytest
import os
from pathlib import Path
from playwright.sync_api import Page
from dotenv import load_dotenv

# Load .env from project root (parent of tests/), regardless of cwd
_env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=_env_path)


@pytest.fixture(scope="function", autouse=True)
def before_each_after_each(page: Page):
    print("before the test runs")

    base_url = os.getenv("BASE_URL")
    if not base_url:
        raise ValueError("BASE_URL is not set. Check your .env file and that it is loaded from the project root.")
    # Go to the starting url before each test.
    page.goto(base_url, timeout=60_000)
    # page.wait_for_load_state('domcontentloaded')
    yield
    print("after the test runs")