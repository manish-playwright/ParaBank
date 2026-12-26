class AccountServices:
    def __init__(self, page):
        self.page = page

    def open_account(self, account_type="1", from_account_id=None):
        self.page.goto("https://parabank.parasoft.com/parabank/openaccount.htm")
        if (
            self.page.locator("#type").count() == 0
            or self.page.locator("#fromAccountId option").count() == 0
            or not self.page.locator('input[type="button"][value="Open New Account"]').is_visible()
        ):
            raise RuntimeError("No account source is available to open a new account")
        self.page.locator("#type").select_option(value=account_type)
        if from_account_id:
            self.page.locator("#fromAccountId").select_option(value=from_account_id)
        self.page.locator('input[type="button"][value="Open New Account"]').click()
        self.page.locator("#newAccountId").wait_for(state="attached", timeout=30000)
        account_id = self.page.locator("#newAccountId").inner_text()
        return account_id

    def accounts_overview(self):
        self.page.goto("https://parabank.parasoft.com/parabank/overview.htm")
        self.page.get_by_role("heading", name="Accounts Overview").wait_for(timeout=30000)

    def transfer_funds(self, amount="25", from_account_id=None, to_account_id=None):
        self.page.goto("https://parabank.parasoft.com/parabank/transfer.htm")
        if from_account_id:
            self.page.locator("#fromAccountId").select_option(value=from_account_id)
        if to_account_id:
            self.page.locator("#toAccountId").select_option(value=to_account_id)
        self.page.locator("#amount").fill(amount)
        self.page.locator('input[type="submit"][value="Transfer"]').click()
        self.page.get_by_text("Transfer Complete!", exact=False).wait_for(timeout=30000)

    def bill_pay(
        self,
        payee_name="ParaBank Test Payee",
        account="987654321",
        amount="10",
        from_account_id=None,
    ):
        self.page.goto("https://parabank.parasoft.com/parabank/billpay.htm")
        self.page.locator('input[name="payee.name"]').fill(payee_name)
        self.page.locator('input[name="payee.address.street"]').fill("1 Payee Street")
        self.page.locator('input[name="payee.address.city"]').fill("Test City")
        self.page.locator('input[name="payee.address.state"]').fill("CA")
        self.page.locator('input[name="payee.address.zipCode"]').fill("90001")
        self.page.locator('input[name="payee.phoneNumber"]').fill("5555550101")
        self.page.locator('input[name="payee.accountNumber"]').fill(account)
        self.page.locator('input[name="verifyAccount"]').fill(account)
        self.page.locator('input[name="amount"]').fill(amount)
        if from_account_id:
            self.page.locator('select[name="fromAccountId"]').select_option(value=from_account_id)
        self.page.locator('input[type="submit"][value="Send Payment"]').click()
        self.page.get_by_role("heading", name="Bill Payment Complete").wait_for(timeout=30000)

    def find_transactions(self, account_id=None, amount="25"):
        self.page.goto("https://parabank.parasoft.com/parabank/findtrans.htm")
        if account_id:
            self.page.locator("#accountId").select_option(value=account_id)
        self.page.locator("#amount").fill(amount)
        self.page.locator('button:has-text("Find Transactions")').last.click()
        self.page.wait_for_timeout(1000)

    def update_profile(self):
        self.page.goto("https://parabank.parasoft.com/parabank/updateprofile.htm")
        self.page.locator('input[name="customer.firstName"]').fill("ParaBank")
        self.page.locator('input[name="customer.lastName"]').fill("Automation")
        self.page.locator('input[name="customer.address.street"]').fill("2 Updated Street")
        self.page.locator('input[name="customer.address.city"]').fill("Test City")
        self.page.locator('input[name="customer.address.state"]').fill("CA")
        self.page.locator('input[name="customer.address.zipCode"]').fill("90001")
        self.page.locator('input[name="customer.phoneNumber"]').fill("5555550102")
        self.page.locator('input[value="Update Profile"]').click()
        self.page.wait_for_load_state("domcontentloaded", timeout=30000)

    def request_loan(self, amount="1000", down_payment="100", from_account_id=None):
        self.page.goto("https://parabank.parasoft.com/parabank/requestloan.htm")
        self.page.locator("#amount").fill(amount)
        self.page.locator("#downPayment").fill(down_payment)
        if from_account_id:
            self.page.locator("#fromAccountId").select_option(value=from_account_id)
        self.page.locator('input[type="submit"][value="Apply Now"]').click()
        self.page.get_by_text("Loan Request", exact=False).wait_for(timeout=30000)

    def logout(self):
        self.page.locator('a[href="logout.htm"]').click()
        self.page.get_by_role("link", name="Register").wait_for(timeout=30000)
