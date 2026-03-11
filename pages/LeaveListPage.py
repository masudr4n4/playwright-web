"""Leave List and Apply Leave page objects."""
import re
from playwright.sync_api import Page, expect

from pages.base import BasePage


class LeaveListPage(BasePage):
    """OrangeHRM Leave List page."""

    def __init__(self, page: Page, base_url: str) -> None:
        super().__init__(page, base_url)

    def goto_leave_list(self) -> None:
        """Navigate to Leave -> Leave List."""
        self.page.get_by_role("link", name=re.compile(r"Leave", re.I)).first.click()
        self.page.get_by_role("link", name=re.compile(r"Leave List", re.I)).first.click()
        self.page.wait_for_load_state("domcontentloaded")

    def expect_leave_list_loaded(self) -> None:
        """Assert leave list or empty state is visible."""
        # Table or "No Records" / filter section
        table = self.page.get_by_role("table")
        no_records = self.page.get_by_text(re.compile(r"No (Records|Leave)|No records", re.I))
        expect(table.or_(no_records)).to_be_visible(timeout=15_000)

    def goto_apply_leave(self) -> None:
        """Navigate to Leave -> Apply."""
        self.page.get_by_role("link", name=re.compile(r"Leave", re.I)).first.click()
        self.page.get_by_role("link", name=re.compile(r"Apply", re.I)).first.click()
        self.page.wait_for_load_state("domcontentloaded")

    def expect_apply_form_visible(self) -> None:
        """Assert apply leave form is visible."""
        # Leave type dropdown or From date
        leave_type = self.page.get_by_text(re.compile(r"Leave Type|Leave type", re.I)).first
        from_label = self.page.get_by_text(re.compile(r"From Date|From date", re.I)).first
        expect(leave_type.or_(from_label)).to_be_visible(timeout=10_000)

    def select_leave_type(self, leave_type_name: str) -> None:
        """Select leave type from dropdown."""
        self.page.get_by_role("combobox").first.click()
        self.page.get_by_role("option", name=re.compile(re.escape(leave_type_name), re.I)).click()

    def fill_from_date(self, date_str: str) -> None:
        """Fill from date (format depends on app, e.g. YYYY-MM-DD)."""
        self.page.get_by_placeholder(re.compile(r"yyyy-mm-dd|From", re.I)).first.fill(date_str)

    def fill_to_date(self, date_str: str) -> None:
        self.page.get_by_placeholder(re.compile(r"yyyy-mm-dd|To", re.I)).first.fill(date_str)

    def fill_comment(self, text: str) -> None:
        comment = self.page.get_by_placeholder(re.compile(r"Comment|Comments", re.I))
        if comment.count() > 0:
            comment.first.fill(text)

    def click_apply_button(self) -> None:
        """Click Apply button on apply leave form."""
        self.page.get_by_role("button", name=re.compile(r"Apply", re.I)).click()
