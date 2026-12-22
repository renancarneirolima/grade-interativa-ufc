import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "cinema-audiovisual"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE + "/")
        page.get_by_role("searchbox", name="Nome do curso").fill("cinema")
        link = page.get_by_role("link", name="Cinema e Audiovisual", exact=True)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Cinema e Audiovisual")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(20)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/64 h", "0/288 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        for ident, previous, count in [("ICA0520","ICA0148",5),("ICA0152","ICA0520",18),("ICA0153","ICA0152",1)]:
            card(ident).click()
            expect(card(previous)).to_have_class(re.compile("pending-prereq"))
            expect(page.locator(".pending-prereq")).to_have_count(count)
            page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(103)
        expect(page.locator("#free-optative")).to_contain_text("0 / 320 h")
        page.locator(".optative-choice").filter(has_text="Criação de Efeitos Sonoros").click()
        expect(page.locator("#panel")).to_contain_text("Oficina de Som")
        expect(page.locator(".hours-breakdown dd")).to_have_text(["16 h","16 h"])
        page.locator("#close").click()
        if width == 1440:
            req = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            keys = ["HD0291","HD1026","HD1031","HD1036","HD1042","HD1045","HG0083","HG0113","HG0114","HG0115"]
            opts = [{"id":"opt-"+k,"name":"Optativa","hours":64,"semester":8} for k in keys]
            opts += [{"id":"opt-ICA0163","name":"A Voz no Audiovisual II","hours":32,"semester":8},
                     {"id":"free-cinema-complete","name":"Horas livres","hours":320,"semester":8,"free":True}]
            for ext in (287,288):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:cinema-audiovisual:2024.1:PlanV1",JSON.stringify(x))""",
                    {"done":req+[x["id"] for x in opts],"optatives":opts,"hours":{"CINE0002":64,"EXT0033":ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{2592+ext} de 2880 h curriculares")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=letras-libras-licenciatura")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/cinema-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Cinema: estágio, TCC, extensão e optativas em {width}px")
    browser.close()
