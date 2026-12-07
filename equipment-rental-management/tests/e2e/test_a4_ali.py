import os
import uuid

from playwright.sync_api import Page, expect

BASE_URL = os.environ.get("BASE_URL", "http://localhost:5000")


def test_add_equipment_success(page: Page):
    name = f"Drill-{uuid.uuid4().hex[:8]}"

    page.goto(f"{BASE_URL}/ui/equipment")
    page.fill("input[name=name]", name)
    page.fill("input[name=category]", "Power Tools")
    page.fill("input[name=total_units]", "3")
    page.click("button:has-text('Add Equipment')")

    row = page.locator("tr", has_text=name)
    expect(row).to_have_count(1)
    expect(row).to_contain_text("Power Tools")
    expect(row.locator("td").nth(3)).to_have_text("3")
    expect(row.locator("td").nth(4)).to_have_text("3")


def test_add_renter_invalid_email(page: Page):
    name = f"Renter-{uuid.uuid4().hex[:8]}"

    page.goto(f"{BASE_URL}/ui/renters")
    page.fill("input[name=name]", name)
    page.fill("input[name=email]", "not-an-email")
    page.click("button:has-text('Add Renter')")

    expect(page).to_have_url(f"{BASE_URL}/ui/renters")
    assert page.eval_on_selector("input[name=email]", "el => el.validity.valid") is False
    expect(page.locator("tr", has_text=name)).to_have_count(0)
