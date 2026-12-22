import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "danca-bacharelado"
name = "Dança (Bacharelado)"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("danca")
        link = page.get_by_role("link", name=name, exact=True)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text(name)
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(26)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/96 h", "0/192 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        for ident, req in [("ICA1297", "ICA3418"), ("ICA3413", "ICA3410")]:
            card(ident).click()
            expect(card(req)).to_have_class(re.compile("pending-prereq"))
            page.locator("#close").click()
        card("ICA3420").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["48 h", "48 h"])
        expect(page.locator(".hours-breakdown dt").last).to_have_text("Extensão")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(104)
        expect(page.locator("#free-optative")).to_contain_text("0 / 224 h")
        page.locator(".optative-choice").get_by_text("Estágio em Dança I", exact=True).click()
        expect(page.locator("#panel")).to_contain_text("Estágio não obrigatório")
        expect(page.locator(".hours-breakdown dd")).to_have_text("96 h")
        page.locator("#close").click()
        if width == 1440:
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id":"opt-"+k,"name":"Optativa","hours":h,"semester":8} for k,h in [
                ("ICA3425",96),("ICA3426",96),("ICA3428",96),("ICA1286",64),
                ("ICA1348",64),("ICA3282",64),("ICA1284",64)]]
            opts.append({"id":"free-danca-complete","name":"Horas livres","hours":224,"semester":8,"free":True})
            for ext in (191,192):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:danca-bacharelado:2024.2:PlanV1",JSON.stringify(x))""",
                    {"done":reqs+[x["id"] for x in opts],"optatives":opts,"hours":{"DAN0002":96,"EXT0068":ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{2688+ext} de 2880 h curriculares")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=cinema-audiovisual")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/danca-bacharelado-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Dança bacharelado: TCC, extensão, estágios optativos e progresso em {width}px")
    browser.close()
