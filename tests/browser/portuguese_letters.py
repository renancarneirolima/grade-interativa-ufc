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
        page.get_by_role("searchbox", name="Nome do curso").fill("letras portugues")
        link = page.get_by_role("link", name="Letras – Português", exact=True)
        assert "letras-portugues.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Letras – Português")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(37)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/100 h", "0/188 h"])
        expect(page.locator(".term").get_by_text("Trabalho de Conclusão", exact=False)).to_have_count(0)
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("HB0037").click()
        for key in ("HB0001","HB0042","HB0044","HB0045"):
            expect(card(key)).to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text("96 h")
        page.locator("#close").click()
        card("HG0075").click()
        expect(card("HG0074")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("HB0046").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["44 h","10 h","10 h"])
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(68)
        expect(page.locator("#free-optative")).to_contain_text("0 / 128 h")
        page.locator(".optative-choice").filter(has_text="Letramento e Escrita").click()
        expect(page.locator("#detail")).to_contain_text("Leitura e Produção de Textos Acadêmicos")
        page.locator("#close").click()
        if width == 1440:
            required = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            ids = [("HB0013",64),("HB0014",64),("HB0015",64),("HB0016",64),("HB0017",64),
                   ("HB0790",64),("HB0791",64),("HB0024",32)]
            opts = [{"id":"opt-"+i,"name":i,"hours":h,"semester":7} for i,h in ids]
            def seed(extension):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:letras-portugues:2024.1:PlanV1",JSON.stringify(x))""",
                    {"done":required+[x["id"] for x in opts],"optatives":opts,"hours":{"LPO0001":100,"EXT0031":extension}})
                page.reload()
            seed(187)
            expect(page.locator("#percent")).to_have_attribute("title", "3199 de 3200 h curriculares")
            seed(188)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3200 h")
            page.goto(BASE + "/?curso=historia")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/letras-portugues-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Letras – Português: extensão, estágios, optativas, ausência de TCC e isolamento em {width}px")
    browser.close()
