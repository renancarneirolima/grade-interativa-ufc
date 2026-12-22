import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 850})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(BASE + "/")
        page.get_by_role("searchbox", name="Nome do curso").fill("ciencia da computacao")
        home = page.get_by_role("link", name="Ciência da Computação", exact=True)
        assert "ciencia-computacao.svg" in home.evaluate("el => getComputedStyle(el).backgroundImage")
        home.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Ciência da Computação")
        assert "ciencia-computacao.svg" in banner.evaluate("el => getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/64 h", "0/320 h"])
        extension = page.locator('[data-course-id="gcee"]')
        extension.click()
        expect(page.locator("#hours-input")).to_have_count(0)
        expect(page.locator("#detail")).to_contain_text("64 h aqui e 16 h")
        page.locator("#extension-optatives").click()
        expect(page.locator(".optative-choice:visible")).to_have_count(9)
        page.locator(".optative-choice:visible").filter(has_text="Comunicação com Dados").click()
        expect(page.locator("#detail")).to_contain_text("Introdução à Ciência de Dados ou Visualização de Dados")
        page.locator("#close").click()
        if width == 1440:
            regular = page.locator(".term [data-course-id]").evaluate_all("cards => cards.map(c => c.dataset.courseId)")
            gcee = ["CK0099", "CK0271", "CK0273", "CK0411", "CK0274"]
            ordinary = ["CK0214", "TI0165"]
            extras = ["CB0536","CC0325","ED0049","HLL0077","PC0353","CB0802","tcc"]
            def load(ids):
                items = [{"id": "opt-"+k, "name": k, "hours": 64, "semester": 7} for k in ids]
                page.evaluate("""plan=>localStorage.setItem(
                    "ufcPlanner:ciencia-computacao:2024.1:PlanV1",JSON.stringify(plan))""",
                    {"done": regular + ["opt-"+k for k in ids], "optatives": items,
                     "hours": {"gcee": 320, "CCP0001":64}})
                page.reload()
            load(["TI0165"])
            expect(extension.locator(".tag")).to_have_text("0/320 h")
            expect(page.locator("#percent")).to_have_attribute("title", "2304 de 3200 h curriculares")
            load(gcee[:4])
            expect(extension.locator(".tag")).to_have_text("256/320 h")
            expect(page.locator("#percent")).to_have_attribute("title", "2528 de 3200 h curriculares")
            load(gcee + ordinary)
            expect(extension.locator(".tag")).to_have_text("320/320 h")
            expect(extension).to_have_class(re.compile(r"\bdone\b"))
            expect(page.locator("#hours")).to_have_text("2784 h")
            expect(page.locator("#percent")).to_have_attribute("title", "2720 de 3200 h curriculares")
            page.locator("#optatives").click()
            expect(page.locator(".elective-groups dd")).to_have_text(["192 / 672 h","320 / 320 h"])
            page.locator("#close").click()
            load(gcee + ordinary + extras)
            expect(page.locator("#percent")).to_have_text("100%")
        banner.screenshot(path=f"/tmp/ciencia-computacao-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Ciência da Computação: arte, optativas de extensão e contagem em {width}px")
    browser.close()
