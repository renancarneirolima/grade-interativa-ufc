import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "fisioterapia"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("fisioterapia")
        link = page.get_by_role("link", name="Fisioterapia", exact=True)
        expect(page.locator("#explore-cards .course-choice:visible")).to_have_count(1)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Fisioterapia")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(10)
        expect(page.locator(".term [data-course-id]")).to_have_count(36)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/96 h", "0/373 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("FIS0093").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["896 h"])
        expect(page.locator("#detail")).to_contain_text("9º e 10º")
        expect(page.locator(".pending-prereq")).to_have_count(12)
        page.locator("#close").click()
        card("FIS0077").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["24 h", "8 h"])
        expect(card("FIS0072")).to_have_class(re.compile("pending-prereq"))
        expect(card("FIS0075")).not_to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(21)
        expect(page.locator("#free-optative")).to_contain_text("0 / 64 h")
        page.locator(".optative-choice").filter(has_text="Fisioterapia Esportiva").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["32 h", "96 h"])
        expect(page.locator("#detail")).to_contain_text("Bases do Tratamento Fisioterapêutico II")
        page.locator("#close").click()
        if width == 1440:
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id": "free-fisioterapia", "name": "Horas livres", "hours": 64, "semester": 8, "free": True}]
            opts += [{"id": "opt-" + k, "name": "Optativa", "hours": 64, "semester": 8} for k in
                     ("FIS0083",)]
            for selected, ext, total in ((opts[:-1], 373, 4293), (opts, 372, 4356), (opts, 373, 4357)):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:fisioterapia:2025.1:PlanV1",JSON.stringify(x))""",
                    {"done": reqs + [x["id"] for x in selected], "optatives": selected,
                     "hours": {"FST0002": 96, "EXT0095": ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{total} de 4357 h curriculares")
                if total < 4357:
                    expect(page.locator("#percent")).not_to_have_text("100%")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=ciencias-economicas")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/fisioterapia-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Fisioterapia: estágio, monografia, extensão, optativas e progresso em {width}px")
    browser.close()
