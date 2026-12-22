import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "ciencias-atuariais"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("ciencias atuariais")
        link = page.get_by_role("link", name="Ciências Atuariais", exact=True)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Ciências Atuariais")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(29)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/124 h", "0/300 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("ED0142").click()
        expect(page.locator("#detail")).to_contain_text("Correquisitos")
        expect(page.locator("#detail")).to_contain_text("Matemática Atuarial I")
        expect(card("ED0171")).to_have_class(re.compile("pending-prereq"))
        expect(card("ED0141")).not_to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("ED0259").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["72 h"])
        expect(card("ED0258")).to_have_class(re.compile("pending-prereq"))
        expect(card("ED0238")).not_to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(33)
        expect(page.locator("#free-optative")).to_contain_text("0 / 192 h")
        page.locator("#close").click()
        if width == 1440:
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id": "free-atuaria", "name": "Horas livres", "hours": 192, "semester": 8, "free": True}]
            opts += [{"id": "opt-" + k, "name": "Optativa", "hours": 64, "semester": 8} for k in
                     ("AI0193","ED0140","ED0145","ED0175","ED0177","ED0216","ED0243","ED0244")]
            for selected, ext, total in ((opts[:-1], 300, 2936), (opts, 299, 2999), (opts, 300, 3000)):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:ciencias-atuariais:2019.1:PlanV1",JSON.stringify(x))""",
                    {"done": reqs + [x["id"] for x in selected], "optatives": selected,
                     "hours": {"CAT0002": 124, "EXT0009": ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{total} de 3000 h curriculares")
                if total < 3000:
                    expect(page.locator("#percent")).not_to_have_text("100%")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=administracao")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/atuaria-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Ciências Atuariais: correquisito, TCC, optativas e progresso em {width}px")
    browser.close()
