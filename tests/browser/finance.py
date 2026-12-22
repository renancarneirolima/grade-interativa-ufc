import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "financas"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("financas")
        link = page.get_by_role("link", name="Finanças", exact=True)
        expect(page.locator("#explore-cards .course-choice:visible")).to_have_count(1)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Finanças")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(28)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/248 h", "0/320 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("FNA0034").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["128 h"])
        expect(card("FNA0004")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("FNA0036").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["192 h"])
        expect(page.locator("#detail")).to_contain_text("cursar Monografia I antes")
        expect(card("FNA0034")).not_to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(30)
        expect(page.locator("#free-optative")).to_contain_text("0 / 192 h")
        page.locator(".optative-choice").filter(has_text="Econometria para Finanças II").click()
        expect(page.locator("#detail")).to_contain_text("Econometria para Finanças I")
        page.locator("#close").click()
        if width == 1440:
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id": "free-financas", "name": "Horas livres", "hours": 192, "semester": 8, "free": True}]
            opts += [{"id": "opt-" + k, "name": "Optativa", "hours": 64, "semester": 8} for k in
                     ("FNA0005","FNA0017","FNA0020","FNA0074")]
            for selected, ext, total in ((opts[:-1], 320, 2936), (opts, 319, 2999), (opts, 320, 3000)):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:financas:2026.1:PlanV1",JSON.stringify(x))""",
                    {"done": reqs + [x["id"] for x in selected], "optatives": selected,
                     "hours": {"FNA0016": 248, "EXT0089": ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{total} de 3000 h curriculares")
                if total < 3000:
                    expect(page.locator("#percent")).not_to_have_text("100%")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=ciencias-economicas")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/financas-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Finanças: monografias, extensão, optativas e progresso em {width}px")
    browser.close()
