# test_Aboutus.py

from pages.Aboutus import Aboutus

def test_Aboutus(page):

    about_obj = Aboutus(page)

    about_obj.Aboutus_clicking()