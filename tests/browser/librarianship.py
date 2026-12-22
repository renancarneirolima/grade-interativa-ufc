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
        page.get_by_role("searchbox", name="Nome do curso").fill("biblioteconomia")
        link = page.get_by_role("link", name="Biblioteconomia", exact=True)
        assert "biblioteconomia.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Biblioteconomia")
        assert "biblioteconomia.svg" in banner.evaluate("el=>getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(39)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/96 h", "0/104 h"])
        expect(page.locator(".foot")).to_contain_text("ingressantes a partir de 2023.1")
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("HJ0088").click()
        expect(card("HJ0078")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator("#detail")).not_to_contain_text("HJ0022")
        page.locator("#close").click()
        for key in ("HJ0066", "HJ0089"):
            card(key).click()
            expect(page.locator(".pending-prereq")).to_have_count(36)
            expect(card("HJ0088")).to_have_class(re.compile("pending-prereq"))
            expect(page.locator("#detail")).to_contain_text("Correquisitos")
            expect(page.locator("#detail")).to_contain_text("Atuação e Ética Profissional")
            if key == "HJ0066":
                expect(page.locator(".hours-breakdown dd")).to_have_text("288 h")
            else:
                expect(page.locator("#detail")).to_contain_text("Para agendar a defesa")
            page.locator("#close").click()
        card("HJ0072").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["48 h","16 h"])
        page.locator("#toggle").click()
        page.locator("#close").click()
        expect(card("EXT0091").locator(".tag")).to_have_text("0/104 h")
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(28)
        expect(page.locator("#free-optative")).to_contain_text("0 / 128 h")
        page.locator(".optative-choice").filter(has_text="Bibliometria: Teoria e Prática").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["30 h","30 h","4 h"])
        page.locator("#close").click()
        if width == 1440:
            required = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id":"opt-"+i,"name":i,"hours":64,"semester":8} for i in
                    ("HJ0094","HJ0020","HJ0069","HJ0056")]
            opts.append({"id":"free-0","name":"Optativa Livre","hours":56,"semester":8,"free":True})
            def seed(ext):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:biblioteconomia:2022.1:PlanV1",JSON.stringify(x))""",
                    {"done":required+[x["id"] for x in opts],"optatives":opts,"hours":{"BIBLI0002":96,"EXT0091":ext}})
                page.reload()
            seed(103)
            expect(page.locator("#percent")).to_have_attribute("title", "3199 de 3200 h curriculares")
            seed(104)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3200 h")
            page.goto(BASE + "/?curso=zootecnia")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/biblioteconomia-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Biblioteconomia: correquisitos, extensão, pesquisa e horas em {width}px")
    browser.close()
