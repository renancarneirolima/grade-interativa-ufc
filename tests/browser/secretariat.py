import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "secretariado-executivo"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("secretariado noturno")
        link = page.get_by_role("link", name="Secretariado Executivo", exact=True)
        expect(page.locator("#explore-cards .course-choice:visible")).to_have_count(1)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Secretariado Executivo")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(27)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/60 h", "0/244 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("ED0237").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["40 h", "40 h"])
        expect(card("ED0070")).to_have_class(re.compile("pending-prereq"))
        expect(card("ED0068")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("ED0226").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["64 h", "64 h"])
        expect(card("ED0071")).to_have_class(re.compile("pending-prereq"))
        expect(card("ED0224")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(52)
        expect(page.locator("#free-optative")).to_contain_text("0 / 128 h")
        page.locator(".optative-choice").filter(has_text=re.compile(r"Específicos II")).click()
        expect(page.locator("#detail")).to_contain_text("Língua Espanhola para Fins Específicos I")
        page.locator("#close").click()
        if width == 1440:
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id": "free-secretariado-executivo", "name": "Horas livres", "hours": 128, "semester": 8, "free": True}]
            opts += [{"id": "opt-" + k, "name": "Optativa", "hours": 64, "semester": 8} for k in
                     ("ED0012","ED0021","ED0022")]
            for selected, ext, total in ((opts[:-1], 244, 2368), (opts, 243, 2431), (opts, 244, 2432)):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:secretariado-executivo:2025.1:PlanV1",JSON.stringify(x))""",
                    {"done": reqs + [x["id"] for x in selected], "optatives": selected,
                     "hours": {"SEC0003": 60, "EXT0072": ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{total} de 2432 h curriculares")
                if total < 2432:
                    expect(page.locator("#percent")).not_to_have_text("100%")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=ciencias-economicas")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/secretariado-executivo-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Secretariado Executivo: estágio, monografia, extensão, optativas e progresso em {width}px")
    browser.close()
