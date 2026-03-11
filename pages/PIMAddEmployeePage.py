"""PIM Add Employee page object."""
import re
from playwright.sync_api import Page, expect

from pages.base import BasePage


class PIMAddEmployeePage(BasePage):
    """OrangeHRM Add Employee form."""

    def __init__(self, page: Page, base_url: str) -> None:
        super().__init__(page, base_url)

    def expect_form_visible(self) -> None:
        """Assert the add employee form is visible."""
        first = self.page.get_by_placeholder("First Name").first
        expect(first).to_be_visible(timeout=10_000)

    def fill_first_name(self, value: str) -> None:
        self.page.get_by_placeholder("First Name").first.fill(value)

    def fill_last_name(self, value: str) -> None:
        self.page.get_by_placeholder("Last Name").first.fill(value)

    def fill_employee_id(self, value: str) -> None:
        """Optional. Some versions use a single 'Employee Id' placeholder."""
        inp = self.page.get_by_placeholder(re.compile(r"Employee Id|Id", re.I)).first
        inp.fill(value)

    def click_save(self) -> None:
        self.page.get_by_role("button", name=re.compile(r"Save", re.I)).click()

    def add_employee_required_only(self, first_name: str, last_name: str) -> None:
        """Fill only required fields and save."""
        self.fill_first_name(first_name)
        self.fill_last_name(last_name)
        self.click_save()
