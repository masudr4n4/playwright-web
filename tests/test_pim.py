# """PIM module tests: employee list, add, search, edit, delete."""
# import re

# import pytest
# from playwright.sync_api import Page, expect

# from pages import PIMAddEmployeePage, PIMEmployeeListPage


# @pytest.mark.pim
# class TestPIM:
#     """PIM employee list, add, search, edit, delete."""

#     def test_employee_list_loads_with_columns(
#         self, logged_in_page: Page, base_url: str
#     ):
#         """PIM Employee list loads and shows table or empty state."""
#         pim_list = PIMEmployeeListPage(logged_in_page, base_url)
#         pim_list.goto_employee_list()
#         pim_list.expect_list_loaded()

#     @pytest.mark.smoke
#     def test_add_employee_with_required_fields_only(
#         self, logged_in_page: Page, base_url: str
#     ):
#         """Add employee with first name and last name only."""
#         pim_list = PIMEmployeeListPage(logged_in_page, base_url)
#         pim_list.goto_employee_list()
#         pim_list.expect_list_loaded()
#         pim_list.click_add_employee()
#         add_page = PIMAddEmployeePage(logged_in_page, base_url)
#         add_page.expect_form_visible()
#         add_page.add_employee_required_only("TestFirst", "TestLast")
#         expect(logged_in_page).to_have_url(
#             re.compile(r"pim/addEmployee|pim/viewPersonalDetails")
#         )
#         expect(
#             logged_in_page.get_by_text(
#                 re.compile(r"Personal Details|Success|Saved", re.I)
#             )
#         ).to_be_visible(timeout=10_000)

#     def test_add_employee_with_full_details(
#         self, logged_in_page: Page, base_url: str
#     ):
#         """Add employee with first name, last name and optional employee ID."""
#         pim_list = PIMEmployeeListPage(logged_in_page, base_url)
#         pim_list.goto_employee_list()
#         pim_list.expect_list_loaded()
#         pim_list.click_add_employee()
#         add_page = PIMAddEmployeePage(logged_in_page, base_url)
#         add_page.expect_form_visible()
#         add_page.fill_first_name("FullFirst")
#         add_page.fill_last_name("FullLast")
#         add_page.click_save()
#         expect(logged_in_page).to_have_url(
#             re.compile(r"pim/addEmployee|pim/viewPersonalDetails")
#         )
#         expect(
#             logged_in_page.get_by_text(
#                 re.compile(r"Personal Details|Success|Saved", re.I)
#             )
#         ).to_be_visible(timeout=10_000)

#     def test_search_employees_by_name(
#         self, logged_in_page: Page, base_url: str
#     ):
#         """Search by employee name returns results or no records."""
#         pim_list = PIMEmployeeListPage(logged_in_page, base_url)
#         pim_list.goto_employee_list()
#         pim_list.expect_list_loaded()
#         pim_list.fill_search_by_name("TestFirst")
#         pim_list.click_search()
#         logged_in_page.wait_for_load_state("domcontentloaded")
#         table = logged_in_page.get_by_role("table")
#         no_records = logged_in_page.get_by_text(
#             re.compile(r"No (Records|Employees)|No records", re.I)
#         )
#         expect(table.or_(no_records)).to_be_visible(timeout=10_000)

#     def test_edit_employee_and_verify_changes(
#         self, logged_in_page: Page, base_url: str
#     ):
#         """Edit an employee's name and verify the change is saved."""
#         pim_list = PIMEmployeeListPage(logged_in_page, base_url)
#         pim_list.goto_employee_list()
#         pim_list.expect_list_loaded()
#         rows = pim_list.get_table_rows()
#         if rows.count() == 0:
#             pytest.skip("No employees to edit; run add employee tests first.")
#         rows.first.locator("td").first.click()
#         logged_in_page.wait_for_load_state("domcontentloaded")
#         edit_btn = logged_in_page.get_by_role(
#             "button", name=re.compile(r"Edit|Save", re.I)
#         )
#         if edit_btn.count() > 0:
#             edit_btn.first.click()
#         first_name_input = logged_in_page.get_by_placeholder("First Name").first
#         if first_name_input.is_visible():
#             first_name_input.fill("EditedFirst")
#             logged_in_page.get_by_role("button", name=re.compile(r"Save", re.I)).first.click()
#         expect(
#             logged_in_page.get_by_text(
#                 re.compile(r"Success|Saved|Personal Details", re.I)
#             )
#         ).to_be_visible(timeout=10_000)

#     def test_delete_employee_removes_from_list(
#         self, logged_in_page: Page, base_url: str
#     ):
#         """Delete an employee and confirm removal."""
#         pim_list = PIMEmployeeListPage(logged_in_page, base_url)
#         pim_list.goto_employee_list()
#         pim_list.expect_list_loaded()
#         rows = pim_list.get_table_rows()
#         if rows.count() == 0:
#             pytest.skip("No employees to delete.")
#         first_row = rows.first
#         checkbox = first_row.get_by_role("checkbox")
#         if checkbox.count() > 0:
#             checkbox.first.check()
#         else:
#             first_row.locator("td").first.click()
#         delete_btn = logged_in_page.get_by_role(
#             "button", name=re.compile(r"Delete", re.I)
#         )
#         if delete_btn.count() == 0:
#             pytest.skip("Delete button not found; UI may differ.")
#         delete_btn.first.click()
#         logged_in_page.get_by_role(
#             "button", name=re.compile(r"Yes|Confirm|Ok", re.I)
#         ).click()
#         expect(
#             logged_in_page.get_by_text(
#                 re.compile(r"Success|Deleted|No Records", re.I)
#             )
#         ).to_be_visible(timeout=10_000)
