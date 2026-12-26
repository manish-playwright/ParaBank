import os

from playwright.sync_api import sync_playwright
import pytest

from config import BASE_URL, load_credentials


@pytest.fixture(scope="session")
def page(request):
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=os.getenv("CI", "").lower() == "true")
    context = browser.new_context(ignore_https_errors=True)
    page = context.new_page()

    page.goto(BASE_URL, wait_until="commit", timeout=60000)
    page.wait_for_load_state("domcontentloaded", timeout=60000)

    yield page

    context.close()
    browser.close()
    p.stop()


@pytest.fixture
def authenticated_page(page):
    credentials = load_credentials()
    page.goto(BASE_URL, wait_until="domcontentloaded", timeout=60000)
    logout = page.locator('a[href="logout.htm"]')
    if logout.count():
        logout.click()
        page.wait_for_load_state("domcontentloaded", timeout=60000)
        page.goto(BASE_URL, wait_until="domcontentloaded", timeout=60000)
    page.locator('input[name="username"]').fill(credentials["username"])
    page.locator('input[name="password"]').fill(credentials["password"])
    page.locator('input[type="submit"][value="Log In"]').click()
    page.get_by_role("heading", name="Accounts Overview").wait_for(timeout=30000)
    return page