import re
from playwright.sync_api import Page, expect


def test_title(page:Page):
     page.goto("https://www.siff.net")
     expect(page).to_have_title(re.compile("SIFF"))

def test_get_join(page:Page):
     page.goto("https://www.siff.net")
     minotaur=page.locator("//main[@id='now']//h3/a[@href='/cinema/in-theaters/minotaur']")
     minotaur.click()
     expect(page).to_have_title("Minotaur")
     minotaur_movie=page.locator("//h1")
     expect(minotaur_movie).to_be_visible()
     expect(minotaur_movie).to_contain_text("Minotaur")


