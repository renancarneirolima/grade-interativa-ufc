import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 850})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE + "/")
        page.get_by_role("searchbox", name="Nome do curso").fill("agronomia")
        link = page.get_by_role("link", name="Agronomia", exact=True)
        assert "agronomia.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Agronomia")
        assert "agronomia.svg" in banner.evaluate("el=>getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(10)
        expect(page.locator(".term [data-course-id]")).to_have_count(60)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/64 h", "0/112 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("AK0043").click()
        expect(card("AK0006")).to_have_class(re.compile("pending-prereq"))
        expect(card("CI1999")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("AK0100").click()
        expect(card("AB0098")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dt")).to_have_text(["Aulas", "Extensão"])
        expect(page.locator(".hours-breakdown dd")).to_have_text(["16 h", "32 h"])
        page.locator("#close").click()
        card("AGRN0002").click()
        expect(page.locator("#detail")).to_contain_text("256 h de estágio")
        expect(page.locator(".hours-breakdown dt")).to_have_text("Estágio")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(91)
        expect(page.locator("#free-optative")).to_contain_text("0 / 80 h")
        if width == 1440:
            required = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            electives = [("AB0001",64),("AB0004",64),("AB0066",48),("AB0068",64),("AB0081",64),("AB0084",48),("AB0096",64),("AB0097",64),("AB0099",32),("AD0241",96),("AB0198",48)]
            opts = [{"id":"opt-"+i,"name":i,"hours":h,"semester":10} for i,h in electives]
            def seed(ext):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:agronomia:2024.2:PlanV1",JSON.stringify(x))""",
                    {"done":required+[x["id"] for x in opts],"optatives":opts,"hours":{"AGRN0005":64,"AGRN0006":ext}})
                page.reload()
            seed(111)
            expect(page.locator("#percent")).to_have_attribute("title", "4479 de 4480 h curriculares")
            seed(112)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("4480 h")
            page.goto(BASE + "/?curso=quimica-licenciatura")
            expect(page.locator("#hours")).to_have_text("0 h")
            page.goto(BASE + "/?curso=agronomia")
            expect(page.locator("#percent")).to_have_text("100%")
        banner.screenshot(path=f"/tmp/agronomia-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Agronomia: pré-requisito alternativo, extensão e carga curricular em {width}px")
    browser.close()
