"""Authentication tests: login, validation, logout. Use one page per module (module_page)."""
import os
import re

import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page, expect

from pages import DashboardPage, LoginPage

load_dotenv()


@pytest.mark.auth
class TestLogin:
    """Login and logout tests."""

    @pytest.mark.smoke
    def test_login_with_valid_credentials_redirects_to_dashboard(
        self, module_page: Page, base_url: str
    ):
        """Valid login redirects to dashboard and URL contains 'dashboard'."""
        username = os.getenv("HRMADMIN_USERNAME")
        password = os.getenv("HRMADMIN_PASSWORD")
        if not username or not password:
            pytest.skip("HRMADMIN_USERNAME and HRMADMIN_PASSWORD must be set in .env")
        login_page = LoginPage(module_page, base_url)
        login_page.login(username, password)
        dashboard = DashboardPage(module_page, base_url)
        dashboard.expect_on_dashboard()

    def test_login_with_invalid_password_shows_error(
        self, module_page: Page, base_url: str
    ):
        """Wrong password shows error message and does not navigate to dashboard."""
        username = os.getenv("HRMADMIN_USERNAME") or "Admin"
        login_page = LoginPage(module_page, base_url)
        login_page.login(username, "WrongPassword123")
        expect(module_page).not_to_have_url(re.compile(r"dashboard"))
        alert = module_page.get_by_role("alert")
        expect(alert).to_be_visible(timeout=5_000)

    def test_login_with_invalid_username_shows_error(
        self, module_page: Page, base_url: str
    ):
        """Wrong username shows error and does not navigate to dashboard."""
        login_page = LoginPage(module_page, base_url)
        login_page.login("InvalidUser", "admin123")
        expect(module_page).not_to_have_url(re.compile(r"dashboard"))
        alert = module_page.get_by_role("alert")
        expect(alert).to_be_visible(timeout=5_000)

    def test_login_with_empty_username_shows_validation(
        self, module_page: Page, base_url: str
    ):
        """Empty username shows validation or error."""
        login_page = LoginPage(module_page, base_url)
        login_page.password_input.fill("something")
        login_page.login_button.click()
        alert = module_page.get_by_role("alert")
        required = module_page.get_by_text("Required", exact=False)
        expect(alert.or_(required)).to_be_visible(timeout=5_000)

    def test_login_with_empty_password_shows_validation(
        self, module_page: Page, base_url: str
    ):
        """Empty password shows validation or error."""
        login_page = LoginPage(module_page, base_url)
        login_page.username_input.fill("Admin")
        login_page.login_button.click()
        alert = module_page.get_by_role("alert")
        required = module_page.get_by_text("Required", exact=False)
        expect(alert.or_(required)).to_be_visible(timeout=5_000)

    def test_logout_redirects_to_login(self, module_page: Page, base_url: str):
        """After logout, user is redirected to login page."""
        username = os.getenv("HRMADMIN_USERNAME")
        password = os.getenv("HRMADMIN_PASSWORD")
        if not username or not password:
            pytest.skip("HRMADMIN_USERNAME and HRMADMIN_PASSWORD must be set in .env")
        login_page = LoginPage(module_page, base_url)
        login_page.login(username, password)
        module_page.wait_for_url(re.compile(r"dashboard"), timeout=15_000)
        module_page.get_by_role("img", name=re.compile(r"profile|user|avatar", re.I)).first.click()
        module_page.get_by_role("menuitem", name=re.compile(r"Logout", re.I)).click()
        expect(module_page).to_have_url(re.compile(r"auth/login|login"))
