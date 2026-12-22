import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "gastronomia"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("gastronomia")
        link = page.get_by_role("link", name="Gastronomia", exact=True)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Gastronomia")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(38)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/128 h", "0/208 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("ICA3366").click()
        expect(card("ICA3364")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("ICA3357").click()
        expect(card("ICA3348")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text(["32 h", "28 h", "4 h"])
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(66)
        expect(page.locator("#free-optative")).to_contain_text("0 / 128 h")
        page.locator(".optative-choice").get_by_text("Panificação Avançada", exact=True).click()
        expect(page.locator("#panel")).to_contain_text("Panificação")
        page.locator("#close").click()
        if width == 1440:
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id":"opt-"+k, "name":"Optativa", "hours":h, "semester":8} for k,h in (
                ("AJ0005",64),("AJ0012",64),("AJ0035",64),("AJ0038",64),("ICA3392",32),("ICA3393",64))]
            opts.append({"id":"free-gastronomy-complete", "name":"Horas livres", "hours":128, "semester":8, "free":True})
            for ext in (207,208):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:gastronomia:2022.1:PlanV1",JSON.stringify(x))""",
                    {"done":reqs+[x["id"] for x in opts], "optatives":opts, "hours":{"GTM0001":128, "EXT0012":ext}})
                page.reload()
                expect(page.locator(".parallel-cards .tag")).to_have_text(["128/128 h", f"{ext}/208 h"])
                expect(page.locator("#percent")).to_have_attribute("title", f"{2880+ext} de 3088 h curriculares")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=design-moda")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/gastronomia-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Gastronomia: extensão, TCC, optativas e progresso em {width}px")
    browser.close()
