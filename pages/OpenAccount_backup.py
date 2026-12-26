# from playwright.sync_api import sync_playwright
# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     page = browser.new_page()
#     page.goto("https://parabank.parasoft.com/")
#     print (page.title())
#     page.wait_for_timeout(5000)

class OpenAccount:

    def __init__(self, page):

        self.page = page

        # Account Services >> Open New Savings Account

        self.OpenAccount = page.locator('//a[@href="openaccount.htm"]')

        self.AccountType = page.locator('(//select[@id="type"])[1]')

        self.OpenButton = page.locator('//input[@type="button"]')

        self.Logout = page.locator('//a[@href="logout.htm"]')


    def OpenAccount_clicking(self):

        # Click Open New Account
        self.OpenAccount.click()

        # Select Savings Account
        self.AccountType.select_option(value="1")

        # Click Open New Account button
        self.OpenButton.click()

        # Wait for page load
        self.page.wait_for_load_state("load")

        # Print page title
        print(self.page.title())

        # Logout
        self.Logout.click()