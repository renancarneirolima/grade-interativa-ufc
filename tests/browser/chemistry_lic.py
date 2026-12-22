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
        search = page.get_by_role("searchbox", name="Nome do curso")
        search.fill("quimica licenciatura")
        link = page.get_by_role("link", name="Química (Licenciatura)", exact=True)
        assert "quimica-licenciatura.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Química (Licenciatura)")
        assert "quimica-licenciatura.svg" in banner.evaluate("el=>getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(39)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/80 h", "0/320 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("CE0912").click()
        for key in ("CE0910", "CE0908"):
            expect(card(key)).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        for key, hrs, prereq in (("CE0910", 192, "CE0904"), ("CE0911", 208, "CE0908")):
            card(key).click()
            expect(card(prereq)).to_have_class(re.compile("pending-prereq"))
            expect(page.locator(".hours-breakdown dt")).to_have_text("Estágio")
            expect(page.locator(".hours-breakdown dd")).to_have_text(f"{hrs} h")
            page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(31)
        expect(page.locator("#free-optative")).to_contain_text("0 / 96 h")
        page.locator(".optative-choice").filter(has_text="Físico-Química Teórica IV").click()
        expect(page.locator("#detail")).to_contain_text("referência circular")
        page.locator("#close").click()
        if width == 1440:
            required = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id":"opt-CB0687","name":"Equações Diferenciais I","hours":96,"semester":8}]
            def seed(ext):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:quimica-licenciatura:2024.1:PlanV1",JSON.stringify(x))""",
                    {"done":required+["opt-CB0687"],"optatives":opts,"hours":{"QUI0002":80,"EXT0032":ext}})
                page.reload()
            seed(319)
            expect(page.locator("#percent")).to_have_attribute("title", "3199 de 3200 h curriculares")
            seed(320)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3200 h")
            for other in ("quimica-bacharelado", "quimica"):
                page.goto(BASE + "/?curso=" + other)
                expect(page.locator("#hours")).to_have_text("0 h")
            page.goto(BASE + "/?curso=quimica-licenciatura")
            expect(page.locator("#percent")).to_have_text("100%")
        banner.screenshot(path=f"/tmp/chemistry-lic-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Química licenciatura: estágios, TCC, extensão e progresso isolado em {width}px")
    browser.close()
