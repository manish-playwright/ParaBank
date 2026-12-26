# test_OpenAccount.py

from pages.AccountServices import AccountServices
import pytest


def test_OpenAccount(authenticated_page):
    authenticated_page.goto("https://parabank.parasoft.com/parabank/openaccount.htm")
    if (
        authenticated_page.locator("#fromAccountId option").count() == 0
        or not authenticated_page.locator('input[type="button"][value="Open New Account"]').is_visible()
    ):
        pytest.skip("Demo account has no source account to open a new account")
    account_id = AccountServices(authenticated_page).open_account(account_type="1")
    assert account_id