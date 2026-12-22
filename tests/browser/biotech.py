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
        page.get_by_role("searchbox", name="Nome do curso").fill("biotecnologia")
        home = page.get_by_role("link", name="Biotecnologia", exact=True)
        assert "biotecnologia.svg" in home.evaluate("el => getComputedStyle(el).backgroundImage")
        home.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner).to_have_attribute("data-theme", "biotecnologia")
        expect(banner.locator("h1")).to_have_text("Biotecnologia")
        assert "biotecnologia.svg" in banner.evaluate("el => getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/96 h", "0/326 h"])
        card = lambda id: page.locator(f'[data-course-id="{id}"]')
        close = lambda: page.locator("#close").click()
        card("CI0998").click()
        expect(page.locator("#detail")).to_contain_text("6 h")
        close()
        card("CI0993").click()
        expect(page.locator(".pending-prereq")).to_have_count(7)
        expect(card("CH0929")).to_have_class(re.compile("pending-prereq"))
        close()
        card("CI0995").click()
        expect(card("CI0993")).to_have_class(re.compile("pending-prereq"))
        close()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(46)
        expect(page.locator("#free-optative")).to_contain_text("0 / 128 h")
        page.locator(".optative-choice").filter(has_text="Tecnologia de Leite").click()
        expect(page.locator("#detail")).to_contain_text("Matérias Primas de Origem Animal")
        close()
        if width == 1440:
            add = page.locator("#add-semester")
            remove = page.locator("#remove-semester")
            expect(remove).to_be_hidden()
            for _ in range(5):
                add.click()
            expect(page.locator(".term")).to_have_count(13)
            expect(page.locator("#semester-limit-warning")).to_contain_text("até 12 semestres")
            page.reload()
            expect(page.locator(".term")).to_have_count(13)
            remove.click()
            expect(page.locator("#semester-limit-warning")).to_be_empty()
            reset = page.locator("#reset")
            reset.click()
            reset.click()
            expect(page.locator(".term")).to_have_count(8)
            regular = page.locator(".term [data-course-id]").evaluate_all("cards => cards.map(c => c.dataset.courseId)")
            ids = ["AJ0054", "AJ0055", "DB0103", "PC0353", "HL0747"]
            items = [{"id": "opt-"+k, "name": k, "hours": 64, "semester": 7} for k in ids]
            page.evaluate("""plan=>localStorage.setItem(
                "ufcPlanner:biotecnologia:2019.1:PlanV1",JSON.stringify(plan))""",
                {"done": regular + ["opt-"+k for k in ids], "optatives": items,
                 "hours": {"EXT0002": 326, "BTNC001": 96}})
            page.reload()
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3382 h")
            expect(page.locator("#percent")).to_have_attribute("title", "3382 de 3382 h curriculares")
        banner.screenshot(path=f"/tmp/biotecnologia-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Biotecnologia: 8 semestres, estágio, extensão, optativas e banner em {width}px")
    browser.close()
