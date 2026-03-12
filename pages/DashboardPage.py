"""Dashboard page object for OrangeHRM (post-login)."""
import re
from playwright.sync_api import Page, expect

from pages.base import BasePage


class DashboardPage(BasePage):
    """OrangeHRM dashboard / home page after login."""

    def __init__(self, page: Page, base_url: str) -> None:
        super().__init__(page, base_url)

    def expect_on_dashboard(self) -> None:
        """Assert the current URL is the dashboard."""
        expect(self.page).to_have_url(re.compile(r".*dashboard.*"))

    def get_sidebar_menu(self):
        """Sidebar menu container (for navigation checks)."""
        return self.page.get_by_role("navigation")

    def open_pim_menu(self) -> None:
        """Click PIM in the main menu."""
        self.page.get_by_role("link", name=re.compile(r"PIM", re.I)).first.click()

    def open_leave_menu(self) -> None:
        """Click Leave in the main menu."""
        self.page.get_by_role("link", name=re.compile(r"Leave", re.I)).first.click()

    def open_admin_menu(self) -> None:
        """Click Admin in the main menu."""
        self.page.get_by_role("link", name=re.compile(r"Admin", re.I)).first.click()

    def open_my_info_menu(self) -> None:
        """Click My Info in the main menu (navigates to personal details)."""
        self.page.get_by_role("link", name=re.compile(r"My Info", re.I)).first.click()
