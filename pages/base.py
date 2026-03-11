"""Base page with common behavior."""
from playwright.sync_api import Page


class BasePage:
    """Base class for page objects."""

    def __init__(self, page: Page, base_url: str) -> None:
        self.page = page
        self.base_url = base_url.rstrip("/")

    def goto(self, path: str = "") -> None:
        """Navigate to the given path (relative to base_url)."""
        url = f"{self.base_url}{path}" if path.startswith("/") else f"{self.base_url}/{path}"
        self.page.goto(url, timeout=60_000)
