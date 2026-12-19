class Contactus:

    def __init__(self, page):

        self.page = page

        # Define locators
        self.Contactus = page.locator('(//a[@href="contact.htm"])[1]')

        self.Name = page.locator('//input[@id="name"]')

    def Contactus_clicking(self):

        # Step 1: Navigate to Contact Us
        self.Contactus.click()

        # Step 2: Verify navigation
        print(self.page.url)

        # Step 3: Fill Name
        self.Name.fill("John Doe")

        # Step 4: Print page title
        print(self.page.title())