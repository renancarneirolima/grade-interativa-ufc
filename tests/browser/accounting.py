import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "ciencias-contabeis"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("contabeis noturno")
        link = page.get_by_role("link", name="Ciências Contábeis", exact=True)
        expect(page.locator("#explore-cards .course-choice:visible")).to_have_count(1)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Ciências Contábeis")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(9)
        expect(page.locator(".term [data-course-id]")).to_have_count(37)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/108 h", "0/300 h"])
        expect(page.get_by_role("link", name="Matriz do Noturno")).to_have_attribute("href", re.compile(r"id=657447"))
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("EH0012").click()
        expect(page.locator(".hours-breakdown dt")).to_have_text(["Laboratório"])
        for key in ("EH0037", "EH0004"):
            expect(card(key)).to_have_class(re.compile("pending-prereq"))
        expect(page.locator("#detail")).to_contain_text("atividade optativa separada")
        page.locator("#close").click()
        card("EH0045").click()
        expect(card("EH0038")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text(["32 h"])
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(21)
        expect(page.locator("#free-optative")).to_contain_text("0 / 256 h")
        stage = page.locator(".optative-choice").filter(has_text="Estágio Supervisionado")
        stage.click()
        expect(page.locator("#detail")).to_contain_text("Contabilidade Intermediária II")
        page.locator("#close").click()
        if width == 1440:
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id": "free-cc", "name": "Horas livres", "hours": 256, "semester": 9, "free": True},
                    {"id": "opt-EH0047", "name": "Estágio Supervisionado", "hours": 64, "semester": 9}]
            for selected, ext, total in ((opts[:-1], 300, 2936), (opts, 299, 2999), (opts, 300, 3000)):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:ciencias-contabeis:2023.1:PlanV1",JSON.stringify(x))""",
                    {"done": reqs + [x["id"] for x in selected], "optatives": selected,
                     "hours": {"CCNT0002": 108, "EXT0016": ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{total} de 3000 h curriculares")
                if total < 3000:
                    expect(page.locator("#percent")).not_to_have_text("100%")
            for route in (slug, slug + "-diurno", slug + "-noturno"):
                page.goto(BASE + "/?curso=" + route)
                expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=administracao")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/ciencias-contabeis-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Ciências Contábeis: dois turnos, laboratório, estágio e progresso em {width}px")
    browser.close()
