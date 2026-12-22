import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "jornalismo"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("jornalismo")
        link = page.get_by_role("link", name="Jornalismo", exact=True)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Jornalismo")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(34)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/112 h", "0/320 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("ICA3457").click()
        expect(card("ICA3454")).to_have_class(re.compile("pending-prereq"))
        expect(card("ICA3453")).not_to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text(["180 h"])
        page.locator("#close").click()
        card("EXT0078").click()
        expect(page.locator("#panel")).to_contain_text("110 das 320 h")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(74)
        expect(page.locator("#free-optative")).to_contain_text("0 / 256 h")
        page.locator(".optative-choice").get_by_text("Oficina de Formatos Sonoros", exact=True).click()
        expect(page.locator("#panel")).to_contain_text("Jornalismo Sonoro")
        page.locator("#close").click()
        if width == 1440:
            choices = ["ICA3450","ICA3453","ICA3456","ICA3451","ICA3454","ICA3457"]
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            common = [x for x in reqs if x not in choices]
            opts = [{"id":"opt-"+k,"name":"Optativa","hours":64,"semester":8} for k in ("ICA1438","ICA3439","ICA1439","ICA2012")]
            opts.append({"id":"free-journalism-complete","name":"Horas livres","hours":256,"semester":8,"free":True})
            cases = [
                (choices[:2] + choices[3:], 320, 3148),
                (["ICA3450","ICA3454","ICA3457"], 320, 2840),
                (choices, 319, 3147),
                (choices, 320, 3148),
            ]
            for done, ext, sum_hours in cases:
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:jornalismo:2026.1:PlanV1",JSON.stringify(x))""",
                    {"done":common+done+[x["id"] for x in opts],"optatives":opts,"hours":{"JOR0002":112,"EXT0078":ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{sum_hours} de 3148 h curriculares")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=gastronomia")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/jornalismo-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Jornalismo: trilhas de TCC, extensão e progresso em {width}px")
    browser.close()
