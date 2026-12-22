import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "design-moda"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("moda")
        link = page.get_by_role("link", name="Design de Moda", exact=True)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Design de Moda")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(35)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/192 h","0/304 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("ICA0143").click()
        for req in ("ICA0140", "ICA0087"):
            expect(card(req)).to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text(["32 h","128 h"])
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(65)
        expect(page.locator("#free-optative")).to_contain_text("0 / 320 h")
        page.locator(".optative-choice").get_by_text("Oficina de Alfaiataria", exact=True).click()
        expect(page.locator("#panel")).to_contain_text("Técnicas de Montagem Industrial")
        expect(page.locator("#panel")).to_contain_text("Modelagem Masculina")
        page.locator("#close").click()
        if width == 1440:
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id":"opt-"+k,"name":"Optativa","hours":h,"semester":8} for k,h in [("ICA0030",160),("ICA0040",32)]]
            opts.append({"id":"free-moda-complete","name":"Horas livres","hours":304,"semester":8,"free":True})
            for ext in (303,304):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:design-moda:2023.2:PlanV1",JSON.stringify(x))""",
                    {"done":reqs+[x["id"] for x in opts],"optatives":opts,"hours":{"DSN0001":192,"EXT0022":ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{2608+ext} de 2912 h curriculares")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=danca-bacharelado")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/design-moda-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Design de Moda: extensão, TCC, optativas e progresso em {width}px")
    browser.close()
