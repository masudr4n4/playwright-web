"""Login page object for OrangeHRM."""
import re
from playwright.sync_api import Page

from pages.base import BasePage


class LoginPage(BasePage):
    """OrangeHRM login page."""

    def __init__(self, page: Page, base_url: str) -> None:
        super().__init__(page, base_url)

    @property
    def username_input(self):
        return self.page.get_by_role("textbox", name="username")

    @property
    def password_input(self):
        return self.page.get_by_role("textbox", name="password")

    @property
    def login_button(self):
        return self.page.get_by_role("button", name=re.compile(r"login", re.I))

    @property
    def error_message(self):
        return self.page.get_by_role("alert")

    def goto_login(self) -> None:
        """Navigate to the login page (base URL)."""
        self.goto("")

    def login(self, username: str, password: str) -> None:
        """Enter credentials and click Login."""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def get_error_text(self) -> str:
        """Return the current alert/error text if visible."""
        return self.error_message.text_content() or ""
