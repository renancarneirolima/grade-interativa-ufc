import re

from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda err: errors.append(str(err)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("educacao fisica")
        link = page.get_by_role("link", name="Educação Física (ABI)", exact=True)
        expect(link).to_be_visible()
        assert "educacao-fisica-abi.svg" in link.evaluate("el => getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Educação Física (ABI)")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(4)
        expect(page.locator(".term [data-course-id]")).to_have_count(32)
        expect(page.locator(".parallel-cards .tag")).to_have_count(0)
        expect(page.locator("#optatives")).to_be_hidden()
        expect(page.get_by_text("Esta é a etapa comum", exact=False)).to_contain_text("1.280 h")
        card = lambda id: page.locator(f'[data-course-id="{id}"]')
        card("IEF0323").click()
        expect(page.locator(".hours-breakdown dt")).to_have_text(["Aulas", "Prática"])
        expect(page.locator(".hours-breakdown dd")).to_have_text(["52 h", "12 h"])
        page.locator("#close").click()
        card("IEF0349").click()
        expect(card("IEF0346")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        if width == 1440:
            required = page.locator(".term [data-course-id]").evaluate_all("nodes => nodes.map(c => c.dataset.courseId)")
            page.evaluate("""ids=>localStorage.setItem("ufcPlanner:educacao-fisica-abi:2025.1:PlanV1",JSON.stringify({done:ids}))""",required)
            page.reload()
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#percent")).to_have_attribute("title", "1696 de 1696 h curriculares")
            page.goto(BASE + "/?curso=educacao-fisica")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=pedagogia-noturno")
            expect(page.locator("#optatives")).to_be_visible()
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/educacao-fisica-abi-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Educação Física (ABI): quatro semestres, cargas e requisitos em {width}px")
    browser.close()
