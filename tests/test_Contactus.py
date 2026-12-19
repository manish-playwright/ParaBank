# test_Contactus.py

from pages.Contactus import Contactus

def test_Contactus(page):

    about_obj = Contactus(page)

    about_obj.Contactus_clicking()

