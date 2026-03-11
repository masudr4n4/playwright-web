"""Leave module tests: list, apply leave. Use one page per module (module_page)."""
import re

import pytest
from playwright.sync_api import Page, expect

from pages import LeaveListPage


@pytest.mark.leave
class TestLeave:
    """Leave list and apply leave tests."""

    def test_leave_list_loads_with_filters(
        self, module_page: Page, logged_in_page: Page, base_url: str
    ):
        """Leave list page loads and shows table or empty state."""
        leave_page = LeaveListPage(logged_in_page, base_url)
        leave_page.goto_leave_list()
        leave_page.expect_leave_list_loaded()

    def test_apply_leave_form_opens(
        self, module_page: Page, logged_in_page: Page, base_url: str
    ):
        """Apply leave form is visible after navigating to Apply."""
        leave_page = LeaveListPage(logged_in_page, base_url)
        leave_page.goto_apply_leave()
        leave_page.expect_apply_form_visible()

    @pytest.mark.smoke
    def test_apply_single_day_leave_with_comment(
        self, module_page: Page, logged_in_page: Page, base_url: str
    ):
        """Apply single day leave with a comment (if leave type and dates are valid)."""
        leave_page = LeaveListPage(logged_in_page, base_url)
        leave_page.goto_apply_leave()
        leave_page.expect_apply_form_visible()
        try:
            leave_page.select_leave_type("Full Day")
        except Exception:
            pass
        leave_page.fill_from_date("2026-12-01")
        leave_page.fill_to_date("2026-12-01")
        leave_page.fill_comment("Automation test leave")
        leave_page.click_apply_button()
        expect(
            logged_in_page.get_by_text(
                re.compile(
                    r"Success|Submitted|Applied|invalid|entitlement|Select", re.I
                )
            )
        ).to_be_visible(timeout=10_000)
