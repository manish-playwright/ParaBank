# test_Contactus.py

def test_Contactus(authenticated_page):
    authenticated_page.goto("https://parabank.parasoft.com/parabank/contact.htm")
    authenticated_page.locator("#name").fill("John Doe")
    authenticated_page.locator("#email").fill("john.doe@example.com")
    authenticated_page.locator("#phone").fill("5555550103")
    authenticated_page.locator("#message").fill("Automated test message")
    authenticated_page.locator('input[type="submit"][value="Send to Customer Care"]').click()
    assert "A Customer Care Representative" in authenticated_page.locator("body").inner_text()

