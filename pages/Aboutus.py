# from playwright.sync_api import sync_playwright
# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     page = browser.new_page()
#     page.goto("https://parabank.parasoft.com/")
#     print (page.title())
#     page.wait_for_timeout(5000)

from config import load_credentials


class Aboutus:

    def __init__(self, page):

        self.page = page
        credentials = load_credentials()

    ##login
    #username
        self.page.locator('//input[@type="text"]').fill(credentials["username"])
    #password
        self.page.locator('//input[@name="password"]').fill(credentials["password"])

        self.page.locator('//input[@type="submit"]').click()
        self.page.wait_for_timeout(5000)

    #About us 
        self.Aboutus = page.locator('(//a[@href="about.htm"])[1]')  
        self.page.wait_for_timeout(5000)

    #services
        self.page.locator('(//a[@href="services.htm"])[1]').click()
        self.page.go_back()

    #products
        self.page.locator('(//a[@href="http://www.parasoft.com/jsp/products.jsp"])[1]').click()
        self.page.go_back()

    #Locations
        self.page.locator('(//a[@href="http://www.parasoft.com/jsp/pr/contacts.jsp"])[1]').click()
        self.page.go_back()

    #Adminpage
        self.page.get_by_role("link", name="Admin Page").click()

        self.page.wait_for_timeout(5000)
        self.page.go_back()
    
    # #Account Services >> Open New Savings Account
    # page.locator('//a[@href="openaccount.htm"]').click()
    # page.locator('(//select[@id="type"])[1]').select_option(value="1")
    # page.wait_for_selector('//input[@type="button"]').click()

    #AccountsOverview
        #self.page.locator('//a[@href="overview.htm"]').click()
        self.page.goto("https://parabank.parasoft.com/parabank/index.htm")
        self.page.wait_for_timeout(5000)

    # #logout
    #     self.page.locator('//a[@href="logout.htm"]').click()

    #     self.page.wait_for_timeout(5000)
    #     self.page.wait_for_selector
    #     self.browser.close()

    def Aboutus_clicking(self):

            self.Aboutus.click()

            self.page.wait_for_load_state("load")

            print(self.page.title())  