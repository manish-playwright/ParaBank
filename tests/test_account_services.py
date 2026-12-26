import pytest

from pages.AccountServices import AccountServices


def test_login(authenticated_page):
    assert "Accounts Overview" in authenticated_page.locator("body").inner_text()


def test_accounts_overview(authenticated_page):
    AccountServices(authenticated_page).accounts_overview()


def test_open_new_account(authenticated_page):
    authenticated_page.goto("https://parabank.parasoft.com/parabank/openaccount.htm")
    if (
        authenticated_page.locator("#type").count() == 0
        or authenticated_page.locator("#fromAccountId option").count() == 0
        or not authenticated_page.locator('input[type="button"][value="Open New Account"]').is_visible()
    ):
        pytest.skip("Demo account has no source account to open a new account")
    account_id = AccountServices(authenticated_page).open_account(account_type="1")
    assert account_id


def test_transfer_funds(authenticated_page):
    services = AccountServices(authenticated_page)
    services.accounts_overview()
    account_ids = authenticated_page.locator("#accountTable tbody tr td:first-child").all_inner_texts()
    if len(account_ids) == 0:
        pytest.skip("Demo account has no accounts available for transfer")
    from_account_id = account_ids[0]
    services.transfer_funds(
        amount="25",
        from_account_id=from_account_id,
        to_account_id=from_account_id,
    )


def test_bill_pay(authenticated_page):
    services = AccountServices(authenticated_page)
    services.accounts_overview()
    account_ids = authenticated_page.locator("#accountTable tbody tr td:first-child").all_inner_texts()
    if len(account_ids) == 0:
        pytest.skip("Demo account has no accounts available for bill pay")
    services.bill_pay(amount="10", from_account_id=account_ids[0])


def test_find_transactions(authenticated_page):
    services = AccountServices(authenticated_page)
    services.accounts_overview()
    account_ids = authenticated_page.locator("#accountTable tbody tr td:first-child").all_inner_texts()
    if len(account_ids) == 0:
        pytest.skip("Demo account has no accounts available for transaction search")
    services.find_transactions(account_id=account_ids[0], amount="25")


def test_update_profile(authenticated_page):
    authenticated_page.goto("https://parabank.parasoft.com/parabank/updateprofile.htm")
    update_button = authenticated_page.locator('input[value="Update Profile"]')
    if update_button.count() == 0 or not update_button.is_visible():
        pytest.skip("Demo account profile update button is unavailable")
    AccountServices(authenticated_page).update_profile()


def test_request_loan(authenticated_page):
    services = AccountServices(authenticated_page)
    services.accounts_overview()
    account_ids = authenticated_page.locator("#accountTable tbody tr td:first-child").all_inner_texts()
    if len(account_ids) == 0:
        pytest.skip("Demo account has no accounts available for a loan")
    services.request_loan(
        amount="100",
        down_payment="10",
        from_account_id=account_ids[0],
    )


def test_logout(authenticated_page):
    AccountServices(authenticated_page).logout()
