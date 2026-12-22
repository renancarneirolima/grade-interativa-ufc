import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        page.goto(BASE + "/")
        # No redundant city or link label when every course is in the same city.
        expect(page.locator(".course-choice small")).to_have_count(0)
        card = page.get_by_role("link", name="Engenharia de Alimentos", exact=True)
        expect(card).to_have_accessible_description("10 semestres · 3.868 h")
        card.click()
        page.get_by_role("button", name="Sim", exact=True).click()
        expect(page.locator("#planner-title")).to_have_text("Engenharia de Alimentos")
        expect(page.locator("#pinned-label")).to_be_focused()
        help_panel = page.locator(".grid-help")
        expect(help_panel.locator(".legend")).to_be_hidden()
        help_panel.locator("summary").press("Enter")
        expect(help_panel.locator(".legend")).to_be_visible()
        help_panel.locator("summary").press("Enter")
        expect(help_panel.locator(".legend")).to_be_hidden()
        assert page.evaluate("document.documentElement.scrollWidth") == width
        page.locator('[data-course-id=calc2]').click()
        expect(page.locator("#detail .hours-total")).to_have_text("Total: 64 h")
        expect(page.locator("#detail")).to_contain_text("Pré-requisitos")
        expect(page.locator("#detail")).to_contain_text("(pendente)")
        expect(page.locator("[data-course-id=calc1]")).to_have_class(re.compile("pending-prereq"))
        page.close()
        print(f"Home enxuta, ajuda acessível e pré-requisitos preservados em {width}px")
