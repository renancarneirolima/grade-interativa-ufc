from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 850})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(BASE + "/")
        page.get_by_role("searchbox", name="Nome do curso").fill("engenharia quimica")
        home = page.get_by_role("link", name="Engenharia Química", exact=True)
        assert "quimica.svg" in home.evaluate("el => getComputedStyle(el).backgroundImage")
        home.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner).to_have_attribute("data-theme", "quimica")
        expect(banner.locator("h1")).to_have_text("Engenharia Química")
        assert "quimica.svg" in banner.evaluate("el => getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/120 h", "0/328 h"])
        card = lambda id: page.locator(f'[data-course-id="{id}"]')
        close = lambda: page.locator("#close").click()
        card("TF0021").click()
        expect(page.locator("#detail")).to_contain_text("16 h")
        close()
        card("TF0337").click()
        expect(page.locator("#detail")).to_contain_text("Projeto Industrial I")
        close()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(35)
        expect(page.locator("#free-optative")).to_have_count(0)
        expect(page.locator(".elective-groups dd")).to_have_text(["0 / 112 h", "0 / 32 h"])
        page.locator("#optative-search").fill("humanidades")
        expect(page.locator(".optative-choice:visible")).to_have_count(4)
        page.locator(".optative-choice").filter(has_text="Tecnologia e Sociedade").click()
        expect(page.locator("#detail")).to_contain_text("Grupo: Humanidades")
        close()
        if width == 1440:
            ids = ["HLL0077","LAB0026","TF0026","TF0035"]
            items = [{"id": "opt-"+k, "name": k, "hours": 64, "semester": 9} for k in ids]
            def load(complete):
                page.evaluate("""plan=>localStorage.setItem(
                    "ufcPlanner:quimica:2023.1:PlanV1",JSON.stringify(plan))""",
                    {"done": ["opt-"+k for k in complete], "optatives": items})
                page.reload()
            load(ids[:2])
            expect(page.locator("#hours")).to_have_text("128 h")
            expect(page.locator("#percent")).to_have_attribute("title", "32 de 3600 h curriculares")
            page.locator("#optatives").click()
            expect(page.locator(".elective-groups dd")).to_have_text(["0 / 112 h", "32 / 32 h"])
            close()
            load(ids[2:])
            expect(page.locator("#percent")).to_have_attribute("title", "112 de 3600 h curriculares")
            load(ids)
            expect(page.locator("#hours")).to_have_text("256 h")
            expect(page.locator("#percent")).to_have_attribute("title", "144 de 3600 h curriculares")
        banner.screenshot(path=f"/tmp/quimica-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Engenharia Química: banner, extensão, fontes e grupos optativos em {width}px")
    browser.close()
