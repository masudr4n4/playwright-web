"""Navigation tests: main menu opens correct pages. Use one page per module (module_page)."""
import re

import pytest
from playwright.sync_api import Page, expect

from pages import DashboardPage, LeaveListPage, PIMEmployeeListPage


@pytest.mark.navigation
class TestNavigation:
    """Navigation to PIM, Leave, Dashboard."""

    @pytest.mark.smoke
    def test_navigation_to_pim_employee_list(
        self, module_page: Page, logged_in_page: Page, base_url: str
    ):
        """PIM -> Employee List opens and shows PIM content."""
        pim_list = PIMEmployeeListPage(logged_in_page, base_url)
        pim_list.goto_employee_list()
        pim_list.expect_list_loaded()
        expect(logged_in_page).to_have_url(
            re.compile(r"pim/viewEmployeeList|pim/employeeList")
        )

    def test_navigation_to_leave_list(
        self, module_page: Page, logged_in_page: Page, base_url: str
    ):
        """Leave -> Leave List opens and shows leave content."""
        leave_page = LeaveListPage(logged_in_page, base_url)
        leave_page.goto_leave_list()
        leave_page.expect_leave_list_loaded()
        expect(logged_in_page).to_have_url(
            re.compile(r"leave/viewLeaveList|leave/list")
        )

    def test_dashboard_visible_after_login(
        self, module_page: Page, logged_in_page: Page, base_url: str
    ):
        """Dashboard is visible when logged in."""
        dashboard = DashboardPage(logged_in_page, base_url)
        dashboard.expect_on_dashboard()
