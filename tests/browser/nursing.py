import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width":width,"height":900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("enfermagem")
        link = page.get_by_role("link", name="Enfermagem", exact=True)
        expect(page.locator("#explore-cards .course-choice:visible")).to_have_count(1)
        assert "enfermagem.svg" in link.evaluate("el => getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Enfermagem")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(10)
        expect(page.locator(".term [data-course-id]")).to_have_count(40)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/128 h", "0/32 h"])
        card = lambda id: page.locator(f'[data-course-id="{id}"]')
        card("SQ0218").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["80 h","96 h","16 h"])
        expect(card("SQ0212")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator("#detail")).to_contain_text("O PPC cita")
        page.locator("#close").click()
        card("SQ0223").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["160 h"])
        expect(page.locator(".hours-breakdown")).to_contain_text("Extensão")
        page.locator("#close").click()
        card("SQ0220").click()
        expect(page.locator(".hours-breakdown")).to_contain_text("Prática de estágio")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(32)
        expect(page.locator("#free-optative")).to_contain_text("0 / 96 h")
        page.locator(".optative-choice").filter(has_text="Enfermagem em Cardiologia").click()
        expect(page.locator("#detail")).to_contain_text("Semiologia e Semiotécnica")
        page.locator("#close").click()
        if width == 1440:
            required = page.locator(".term [data-course-id]").evaluate_all("nodes => nodes.map(c => c.dataset.courseId)")
            opts = [
                {"id":"opt-SQ0234", "name":"Enfermagem, Saúde e Meio Ambiente", "hours":32, "semester":10},
                {"id":"free-nursing", "name":"Disciplina Livre", "hours":96,"semester":10,"free":True},
            ]
            def seed(done, ac, ucee):
                page.evaluate("""x=>localStorage.setItem("ufcPlanner:enfermagem:2025.1:PlanV1",JSON.stringify(x))""",
                    {"done":done+[x["id"] for x in opts],"optatives":opts,"hours":{"ENFR0001":ac,"EXT0080":ucee}})
                page.reload()
            seed([i for i in required if i!="SQ0221"],127,31)
            card("SQ0221").click()
            expect(page.locator("#toggle")).to_have_class("locked-action")
            expect(card("ENFR0001")).to_have_class(re.compile("pending-prereq"))
            seed(required,128,31)
            expect(page.locator("#percent")).to_have_attribute("title","4479 de 4480 h curriculares")
            expect(page.locator("#percent")).not_to_have_text("100%")
            seed(required,128,32)
            expect(page.locator("#percent")).to_have_attribute("title","4480 de 4480 h curriculares")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE+"/?curso=odontologia")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/enfermagem-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Enfermagem: internatos, optativas, extensão e progresso em {width}px")
    browser.close()
