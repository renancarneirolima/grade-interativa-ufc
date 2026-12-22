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
        page.get_by_role("searchbox", name="Nome do curso").fill("ciencias sociais")
        expect(page.locator("#explore-cards .course-choice:visible")).to_have_count(2)
        link = page.get_by_role("link", name="Ciências Sociais (Licenciatura)", exact=True)
        assert "sociais-licenciatura.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Ciências Sociais (Licenciatura)")
        expect(banner.locator("h1 br")).to_have_count(1)
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(9)
        expect(page.locator(".term [data-course-id]")).to_have_count(32)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/128 h", "0/320 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("HD1018").click()
        expect(card("HD1017")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text("128 h")
        page.locator("#close").click()
        card("HD1020").click()
        expect(card("HD1019")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text("160 h")
        page.locator("#close").click()
        card("PC0208").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text("64 h")
        expect(page.locator("#detail")).to_contain_text("32 h de Prática como Componente Curricular")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(77)
        expect(page.locator("#free-optative")).to_contain_text("0 / 128 h")
        expect(page.locator(".elective-groups")).to_contain_text("0 / 128 h")
        if width == 1440:
            required = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            ordinary = ["HD1027", "HD1028", "HD1029", "HD1030", "HD1031", "HD1032", "HD1033"]
            special = ["HD1021", "HD1022"]
            def seed(ids, extension):
                opts = [{"id":"opt-"+i,"name":i,"hours":64,"semester":8} for i in ids]
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:sociais-licenciatura:2024.1:PlanV1",JSON.stringify(x))""",
                    {"done":required+[x["id"] for x in opts],"optatives":opts,"hours":{"CSS0001":128,"EXT0015":extension}})
                page.reload()
            seed(ordinary, 320)
            expect(page.locator("#percent")).to_have_attribute("title", "3072 de 3200 h curriculares")
            seed(ordinary[:5]+special, 319)
            expect(page.locator("#percent")).to_have_attribute("title", "3199 de 3200 h curriculares")
            seed(ordinary[:5]+special, 320)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3200 h")
            page.goto(BASE + "/?curso=sociais-bacharelado")
            page.get_by_role("button", name="Não", exact=True).click()
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/sociais-lic-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Ciências Sociais Licenciatura: estágio, TCC, PCC, extensão e isolamento em {width}px")
    browser.close()
