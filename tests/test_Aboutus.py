# test_Aboutus.py

def test_Aboutus(authenticated_page):
    authenticated_page.goto("https://parabank.parasoft.com/parabank/about.htm")
    assert "ParaBank" in authenticated_page.title()