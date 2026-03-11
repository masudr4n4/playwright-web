import os
import re
from dotenv import load_dotenv
from playwright.sync_api import Page, expect

load_dotenv()

def test_get_started_link(page: Page):
    username = os.getenv("HRMADMIN_USERNAME")
    password = os.getenv("HRMADMIN_PASSWORD")
    if not username or not password:
        raise ValueError("HRMADMIN_USERNAME and HRMADMIN_PASSWORD must be set in .env")
    page.get_by_role(role='textbox', name='username').fill(username)
    page.get_by_role(role='textbox', name='password').fill(password)
    page.get_by_role('button',name='login').click()
    page.wait_for_timeout(2000)
    expect(page).to_have_url("http://localhost:8080/web/index.php/dashboard/index")