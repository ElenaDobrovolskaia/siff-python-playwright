import re
from playwright.sync_api import expect


def test_title(page):
     page.goto("https://www.siff.net")

     try:
          page.get_by_role("button", name="Accept").click(timeout=5000)
     except:
          print("Sorry, no cookies today")
     expect(page).to_have_title(re.compile("SIFF", re.IGNORECASE))

def test_movie(page):
     page.goto("https://www.siff.net")
     minotaur = page.locator("//main[@id='now']//h3/a[@href='/cinema/in-theaters/minotaur']")
     minotaur.click(timeout=5000)

     # Minotaur Page
     expect(page).to_have_title(re.compile("Minotaur", re.IGNORECASE))
     minotaur_movie = page.locator("//h1")
     expect(minotaur_movie).to_be_visible()
     expect(minotaur_movie).to_contain_text("Minotaur")


def test_join(page):
     page.goto("https://www.siff.net")

     #Join Page
     join_button= page.locator("//header//a[@href='/support/membership-x26944']")
     join_button.click()

     expect(page.locator("//section[@class='bg-img']")).to_be_visible()

def test_search(page):
     page.goto("https://www.siff.net")

     #Search Bar
     search_toggle= page.locator("//span[@title='Open search']//i[@class='fa fa-search']")
     search_toggle.click()

     search_field = page.locator("//div[@class='search-bar']//input")
     expect(search_field).to_be_visible()
     search_field.clear()
     search_field.fill("Dune")
     page.keyboard.press("Enter")

     #Search results page
     page.wait_for_timeout(5000)
     dune_block=page.locator("//h3/a[@href='/cinema/in-theaters/dune-part-three']")
     expect(dune_block).to_be_visible()



