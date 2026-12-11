import re
from playwright.sync_api import Page, expect


def test_title(page:Page):
     page.goto("https://www.siff.net")
     expect(page).to_have_title(re.compile("SIFF"))

def test_get_join(page:Page):
     page.goto("https://www.siff.net")
     minotaur=page.locator("//main[@id='now']//h3/a[@href='/cinema/in-theaters/minotaur']")
     minotaur.click()

     #Minotaur Page
     expect(page).to_have_title("Minotaur")
     minotaur_movie=page.locator("//h1")
     expect(minotaur_movie).to_be_visible()
     expect(minotaur_movie).to_contain_text("Minotaur")

     #Join Page
     join_button= page.locator("//header//a[@href='/support/membership-x26944']")
     join_button.click()

     expect(page.locator("//section[@class='bg-img']")).to_be_visible()




