import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width":width,"height":900})
        errors = []
        page.on("pageerror",lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("farmacia")
        link = page.get_by_role("link", name="Farmácia", exact=True)
        expect(page.locator("#explore-cards .course-choice:visible")).to_have_count(1)
        assert "farmacia.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        expect(page.locator("#planner-banner h1")).to_have_text("Farmácia")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(10)
        expect(page.locator(".term [data-course-id]")).to_have_count(60)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/56 h", "0/520 h"])
        card = lambda id: page.locator(f'[data-course-id="{id}"]')
        card("CE0003").click()
        expect(page.locator("#detail")).to_contain_text("Química Orgânica Teórica II")
        expect(card("CE0871")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("SI0022").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["16 h"])
        expect(card("SI0017")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        open_opts = lambda: page.get_by_role("button", name="Optativas e Estágio Diferenciado").click()
        open_opts()
        expect(page.locator(".optative-choice")).to_have_count(41)
        expect(page.locator("#free-optative")).to_contain_text("0 / 32 h")
        expect(page.locator(".elective-groups")).to_contain_text("0 / 416 h")
        page.locator(".optative-choice").filter(has_text="Estágio Diferenciado – Farmácia Comunitária").click()
        expect(page.locator("#detail")).to_contain_text("Estágio em Manipulação")
        expect(page.locator(".hours-breakdown dd")).to_have_text(["416 h"])
        expect(page.locator("#optative-semester option")).to_have_count(1)
        page.locator("#confirm-optative").click()
        open_opts()
        page.locator(".optative-choice").filter(has_text="Estágio Diferenciado – Farmácia Hospitalar").click()
        expect(page.locator("#confirm-optative")).to_be_disabled()
        expect(page.locator("#detail")).to_contain_text("Remova a anterior para trocar")
        page.locator("#close").click()
        if width == 1440:
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId).filter(id=>!id.startsWith('opt-'))")
            opt = lambda id, h: {"id":f"opt-{id}","name":"Componente", "hours":h,"semester":10}
            stage, second = opt("SI0285",416),opt("SI0267",416)
            electives = [opt("SI0024",32), {"id":"free-farmacia","name":"Horas livres", "hours":32, "semester":8,"free":True}]
            for selected, ext, done, total in [
                ([stage,second],520,reqs,5136),
                (electives,520,reqs,4784),
                ([stage]+electives,519,reqs,5199),
                ([stage]+electives,520,reqs,5200),
                ([stage,second]+electives,520,reqs,5200),
            ]:
                page.evaluate("""x=>localStorage.setItem("ufcPlanner:farmacia:2025.1:PlanV1",JSON.stringify(x))""",
                    {"done":done+[x["id"] for x in selected],"optatives":selected,"hours":{"FMC0002":56,"EXT0070":ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title",f"{total} de 5200 h curriculares")
                if total<5200: expect(page.locator("#percent")).not_to_have_text("100%")
                else: expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE+"/?curso=fisioterapia")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            page.locator("#planner-banner").screenshot(path=f"/tmp/farmacia-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Farmácia: correquisitos, estágio diferenciado, optativas e extensão em {width}px")
    browser.close()
