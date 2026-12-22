import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "administracao-diurno"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("administracao noturno")
        link = page.get_by_role("link", name="Administração", exact=True)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        expect(page.locator("#explore-cards .course-choice:visible")).to_have_count(1)
        expect(link).to_have_attribute("href", "?curso=administracao")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Administração")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".foot")).to_contain_text("turnos diurno e noturno")
        expect(page.get_by_role("link", name="Matriz do Noturno")).to_have_attribute("href", re.compile(r"id=657452"))
        expect(page.get_by_role("link", name="Matriz Curricular de Administração")).to_have_attribute("href", re.compile(r"id=657446"))
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(25)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/64 h", "0/300 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("ED0396").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["20 h", "60 h"])
        for key in ("ED0115", "ED0183", "ED0185", "ED0207"):
            expect(card(key)).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("ED0211").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["32 h", "96 h"])
        expect(page.locator("#panel")).to_contain_text("não pré-requisito")
        expect(page.locator(".pending-prereq")).to_have_count(0)
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(47)
        expect(page.locator("#free-optative")).to_contain_text("0 / 448 h")
        page.locator("#close").click()
        if width == 1440:
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id": "free-adm", "name": "Horas livres", "hours": 448, "semester": 8, "free": True}]
            opts += [{"id": "opt-" + k, "name": "Optativa", "hours": 64, "semester": 8} for k in
                     ("ED0086","ED0108","ED0112","ED0128","ED0129","ED0132","ED0133","ED0182")]
            for selected, ext, total in ((opts[:-1], 300, 2940), (opts, 299, 3003), (opts, 300, 3004)):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:administracao-diurno:2023.1:PlanV1",JSON.stringify(x))""",
                    {"done": reqs + [x["id"] for x in selected], "optatives": selected,
                     "hours": {"ADM0001": 64, "EXT0097": ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{total} de 3004 h curriculares")
                if total < 3004:
                    expect(page.locator("#percent")).not_to_have_text("100%")
            expect(page.locator("#percent")).to_have_text("100%")
            page.get_by_role("button", name="Definir como meu curso").click()
            for route in ("administracao", "administracao-diurno", "administracao-noturno"):
                page.goto(BASE + "/?curso=" + route)
                expect(page.locator("#percent")).to_have_text("100%")
                expect(banner.locator("h1")).to_have_text("Administração")
                expect(page.get_by_role("dialog")).not_to_be_visible()
            page.goto(BASE)
            expect(page.locator("#current-card").get_by_role("link", name="Administração", exact=True)).to_be_visible()
            page.goto(BASE + "/?curso=filosofia-licenciatura")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/administracao-diurno-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Administração em ambos os turnos: estágio, TCC, optativas e progresso em {width}px")
    browser.close()
