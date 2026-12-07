import re
from playwright.sync_api import Playwright, sync_playwright, expect, Page

def test_remove_equipment_success(page : Page) -> None:

    #add renter process
    page.goto("http://localhost:5000/")
    page.get_by_role("link", name="Manage Renters").click()
    page.get_by_role("textbox", name="Name").click()
    page.get_by_role("textbox", name="Name").fill("mike")
    page.get_by_role("textbox", name="Email").click()
    page.get_by_role("textbox", name="Email").fill("mike@email.com")
    page.get_by_role("button", name="Add Renter").click()
    
    #assert renter was added to the list above
    expect(page.get_by_role("cell", name="mike", exact=True)).to_be_visible()

    #remove the renter
    page.get_by_role("button", name="Delete").click()
    
    #assert the renters name is not present in the list above
    expect(page.get_by_role("cell", name="mike", exact = True)).to_have_count(0)

def test_add_rental_fail(page: Page):

    #test what happens when adding a rental using a equipment and rental ID that are not registered

    page.goto("http://localhost:5000/")

    #go to rentals page and check how many rentals are already listed
    page.get_by_role("link", name="Manage Rentals").click()
    rentals = page.get_by_role("row").count()

    #fill in invalid IDs 
    page.get_by_role("spinbutton", name="Equipment ID").click()
    page.get_by_role("spinbutton", name="Equipment ID").fill("999999999")
    page.get_by_role("spinbutton", name="Renter ID").click()
    page.get_by_role("spinbutton", name="Renter ID").fill("999999999")
    page.get_by_role("button", name="Check Out").click()

    #assert no rental was added using invalid IDs
    expect(page.get_by_role("row")).to_have_count(rentals)

