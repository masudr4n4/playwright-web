"""PIM Employee List page object."""
import re
from playwright.sync_api import Page, expect

from pages.base import BasePage


class PIMEmployeeListPage(BasePage):
    """OrangeHRM PIM Employee List page."""

    def __init__(self, page: Page, base_url: str) -> None:
        super().__init__(page, base_url)

    def goto_employee_list(self) -> None:
        """Navigate to PIM -> Employee List (from any page)."""
        self.page.get_by_role("link", name=re.compile(r"PIM", re.I)).first.click()
        self.page.get_by_role("link", name=re.compile(r"Employee List", re.I)).first.click()
        self.page.wait_for_load_state("domcontentloaded")

    def expect_list_loaded(self) -> None:
        """Assert the employee list/table or empty state is visible."""
        # Either table or "No Records Found" / empty state
        table = self.page.get_by_role("table")
        empty = self.page.get_by_text(re.compile(r"No (Records|Employees)|No records", re.I))
        expect(table.or_(empty)).to_be_visible(timeout=15_000)

    def click_add_employee(self) -> None:
        """Click Add Employee (opens form or navigates to add page)."""
        self.page.get_by_role("button", name=re.compile(r"Add", re.I)).first.click()

    def get_search_employee_name_input(self):
        """Search input for employee name."""
        return self.page.get_by_placeholder("Employee Name").first

    def get_search_id_input(self):
        """Search input for employee ID."""
        return self.page.get_by_role("textbox").filter(has=self.page.locator("input[placeholder*='Id']")).first

    def fill_search_by_name(self, name: str) -> None:
        """Fill employee name in search and trigger search (e.g. Search button)."""
        self.get_search_employee_name_input().fill(name)

    def click_search(self) -> None:
        """Click the Search button."""
        self.page.get_by_role("button", name=re.compile(r"Search", re.I)).click()

    def get_table_rows(self):
        """Table body rows (excluding header)."""
        return self.page.get_by_role("table").locator("tbody tr")
