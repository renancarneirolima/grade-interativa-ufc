from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 850})
        errors = []
        page.on("pageerror", lambda err: errors.append(str(err)))
        page.goto(BASE + "/")
        page.get_by_role("searchbox", name="Nome do curso").fill("ciencia de dados")
        choice = page.get_by_role("link", name="Ciência de Dados", exact=True)
        assert "ciencia-dados.svg" in choice.evaluate("el => getComputedStyle(el).backgroundImage")
        choice.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Ciência de Dados")
        assert "ciencia-dados.svg" in banner.evaluate("el => getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/64 h", "0/64 h", "0/256 h"])
        ucee = page.locator('[data-course-id="EXT0086"]')
        ucee.click()
        page.locator("#hours-input").fill("32")
        page.locator("#save-hours").click()
        expect(ucee.locator(".tag")).to_have_text("32/64 h")
        page.locator("#close").click()
        gcee = page.locator('[data-course-id="gcee"]')
        gcee.click()
        expect(page.locator("#hours-input")).to_have_count(0)
        expect(page.locator("#detail")).to_contain_text("quatro optativas")
        page.locator("#extension-optatives").click()
        expect(page.locator(".optative-choice:visible")).to_have_count(8)
        page.locator(".optative-choice:visible").filter(has_text="Comunicação com Dados").click()
        expect(page.locator("#detail")).to_contain_text("Introdução à Divulgação Científica")
        expect(page.locator("#detail")).to_contain_text("Laboratório de Ciência de Dados")
        page.locator("#close").click()
        if width == 1440:
            required = page.locator(".term [data-course-id]").evaluate_all("cards => cards.map(c => c.dataset.courseId)")
            assert len(required) == 31
            extension = ["CC0463", "CK0411", "CK0412", "CK0413"]
            ordinary = ["CB0613", "CB0614", "CB0667", "CC0293", "CC0282", "CC0285", "HLL0077", "CJ0101"]
            def load(ids, action_hours=64):
                opts = [{"id": "opt-"+key, "name":key, "hours":64, "semester":8} for key in ids]
                page.evaluate("""plan=>localStorage.setItem(
                    "ufcPlanner:ciencia-dados:2024.1:PlanV1",JSON.stringify(plan))""",
                    {"done": required+["opt-"+key for key in ids], "optatives": opts,
                     "hours":{"CC04781":64,"EXT0086":action_hours,"gcee":256}})
                page.reload()
            load(extension[:3])
            expect(gcee.locator(".tag")).to_have_text("192/256 h")
            expect(page.locator("#percent")).to_have_attribute("title", "2448 de 3200 h curriculares")
            load(extension[:3] + ["CK0286"])
            expect(gcee.locator(".tag")).to_have_text("192/256 h")
            expect(page.locator("#percent")).to_have_attribute("title", "2464 de 3200 h curriculares")
            load(extension, 32)
            expect(gcee.locator(".tag")).to_have_text("256/256 h")
            expect(ucee.locator(".tag")).to_have_text("32/64 h")
            expect(page.locator("#percent")).to_have_attribute("title", "2496 de 3200 h curriculares")
            page.locator("#optatives").click()
            expect(page.locator(".elective-groups dd")).to_have_text(["64 / 736 h","256 / 256 h"])
            expect(page.locator("#detail")).to_contain_text("TCC (96 h) é opcional")
            load(extension + ordinary)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3200 h")
        banner.screenshot(path=f"/tmp/ciencia-dados-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Ciência de Dados: arte, UCEE manual e GCEE automático em {width}px")
    browser.close()
