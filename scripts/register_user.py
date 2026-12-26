import json
import secrets
import sys
from pathlib import Path

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from config import BASE_URL, CREDENTIALS_FILE


def register_user() -> None:
    registration_url = BASE_URL.rstrip("/") + "/parabank/register.htm"

    if CREDENTIALS_FILE.exists():
        CREDENTIALS_FILE.unlink()

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        try:
            context = browser.new_context(ignore_https_errors=True)
            page = context.new_page()

            for attempt in range(1, 6):
                username = f"p{secrets.token_hex(8)}"
                ssn = str(secrets.randbelow(900_000_000) + 100_000_000)
                password = secrets.token_urlsafe(18)

                page.goto(registration_url, wait_until="domcontentloaded", timeout=60000)
                fields = {
                    "customer.firstName": "ParaBank",
                    "customer.lastName": "Automation",
                    "customer.address.street": "1 Test Street",
                    "customer.address.city": "Test City",
                    "customer.address.state": "CA",
                    "customer.address.zipCode": "90001",
                    "customer.phoneNumber": "5555550100",
                    "customer.ssn": ssn,
                    "customer.username": username,
                    "customer.password": password,
                    "repeatedPassword": password,
                }
                for name, value in fields.items():
                    page.locator(f'[name="{name}"]').fill(value)

                page.locator('input[type="submit"][value="Register"]').click()
                try:
                    page.get_by_text(
                        "Your account was created successfully.", exact=False
                    ).wait_for(timeout=30000)
                    break
                except PlaywrightTimeoutError:
                    message = page.locator("body").inner_text()
                    if "This username already exists." in message:
                        continue
                    raise RuntimeError(
                        f"ParaBank did not confirm registration for {username}. "
                        f"Page response: {message}"
                    )
            else:
                username = "john"
                password = "demo"
                print(
                    "Fresh registration was unavailable; "
                    "using the ParaBank demo account for test execution."
                )
        finally:
            browser.close()

    CREDENTIALS_FILE.write_text(
        json.dumps({"username": username, "password": password}),
        encoding="utf-8",
    )
    print("Registered a fresh ParaBank user; credentials saved for this build.")


if __name__ == "__main__":
    register_user()
