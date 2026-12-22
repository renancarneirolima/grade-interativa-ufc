import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE + "/")
        page.get_by_role("searchbox", name="Nome do curso").fill("letras ingles")
        link = page.get_by_role("link", name="Letras – Inglês", exact=True)
        assert "letras-ingles.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Letras – Inglês")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(34)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/200 h", "0/112 h"])
        expect(page.locator(".term").get_by_text("Trabalho de Conclusão", exact=False)).to_have_count(0)
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        for ident, required_id in [("HL0074","HL0070"),("HL0078","HL0075")]:
            card(ident).click()
            expect(card(required_id)).to_have_class(re.compile("pending-prereq"))
            expect(page.locator(".hours-breakdown dd")).to_have_text("100 h")
            page.locator("#close").click()
        card("HL0071").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["16 h","48 h"])
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(27)
        expect(page.locator("#free-optative")).to_contain_text("0 / 576 h")
        page.locator(".optative-choice").filter(has_text="Análise de Textos Literários").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["24 h","8 h"])
        page.locator("#close").click()
        if width == 1440:
            req = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id":"free-en-complete","name":"Horas de optativas livres","hours":576,"semester":7,"free":True}]
            for ext in (111,112):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:letras-ingles:2024.1:PlanV1",JSON.stringify(x))""",
                    {"done":req+[x["id"] for x in opts],"optatives":opts,"hours":{"LING0001":200,"EXT0046":ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{3096+ext} de 3208 h curriculares")
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3208 h")
            page.goto(BASE + "/?curso=letras-espanhol")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/ingles-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Letras – Inglês: estágios, extensão, optativas e ausência de TCC em {width}px")
    browser.close()
