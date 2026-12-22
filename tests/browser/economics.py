import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "ciencias-economicas"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("economicas noturno")
        link = page.get_by_role("link", name="Ciências Econômicas", exact=True)
        expect(page.locator("#explore-cards .course-choice:visible")).to_have_count(1)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Ciências Econômicas")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(29)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/83 h", "0/301 h"])
        expect(page.get_by_role("link", name="Matriz do Noturno")).to_have_attribute("href", re.compile(r"id=657449"))
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("CEDN0004").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["192 h"])
        expect(page.locator("#detail")).to_contain_text("monografia ou artigo")
        expect(card("EF0029")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("EF0029").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["48 h", "16 h"])
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(57)
        expect(page.locator("#free-optative")).to_contain_text("0 / 256 h")
        page.locator(".optative-choice").filter(has_text="Comércio Exterior").click()
        expect(page.locator("#detail")).to_contain_text("Microeconomia I")
        expect(page.locator("#detail")).to_contain_text("Macroeconomia I")
        page.locator("#close").click()
        if width == 1440:
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id": "free-economicas", "name": "Horas livres", "hours": 256, "semester": 8, "free": True}]
            opts += [{"id": "opt-" + k, "name": "Optativa", "hours": 64, "semester": 8} for k in
                     ("EE0020","EE0021","EE0044","EE0087","EE0092","EE0093")]
            for selected, ext, total in ((opts[:-1], 301, 2944), (opts, 300, 3007), (opts, 301, 3008)):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:ciencias-economicas:2024.2:PlanV1",JSON.stringify(x))""",
                    {"done": reqs + [x["id"] for x in selected], "optatives": selected,
                     "hours": {"CEDN0003": 83, "EXT0061": ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{total} de 3008 h curriculares")
                if total < 3008:
                    expect(page.locator("#percent")).not_to_have_text("100%")
            for route in (slug, slug + "-diurno", slug + "-noturno"):
                page.goto(BASE + "/?curso=" + route)
                expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=ciencias-contabeis")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/ciencias-economicas-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Ciências Econômicas: dois turnos, TCC, pré-requisitos e progresso em {width}px")
    browser.close()
