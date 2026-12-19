# test_OpenAccount.py

from pages.OpenAccount import OpenAccount

def test_OpenAccount(page):

    about_obj = OpenAccount(page)

    about_obj.OpenAccount_clicking()