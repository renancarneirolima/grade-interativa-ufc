"""O cartão do curso fixado mostra o último progresso calculado pela grade."""
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        page.goto(BASE + "/")
        page.evaluate('localStorage.setItem("ufcPlanner:preferredCourse", "producao")')
        page.reload()
        expect(page.locator(".course-progress")).to_have_count(0)
        page.goto(BASE + "/?curso=producao")
        page.locator("[data-course-id=CB0704]").click()
        page.locator("#toggle").click()
        available = page.locator("#available").inner_text()
        page.goto(BASE + "/")
        progress = page.locator("#current-card .course-progress")
        expect(progress).to_contain_text("1,73%")
        expect(progress).to_contain_text(f"64 de 3.696 h, {available} disciplinas liberadas")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        page.evaluate('localStorage.setItem("ufcPlanner:progress:producao", "{quebrado")')
        page.reload()
        expect(progress).to_have_count(0)
        expect(page.locator("#current-card .course-choice")).to_be_visible()
        page.close()
        print(f"OK: progresso no cartão do curso em {width}px")
    browser.close()
