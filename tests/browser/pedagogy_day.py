import re

from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright


with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("pedagogia diurno")
        link = page.get_by_role("link", name="Pedagogia (Diurno)", exact=True)
        expect(page.locator("#explore-cards .course-choice:visible")).to_have_count(1)
        assert "pedagogia-diurno.svg" in link.evaluate("el => getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Pedagogia (Diurno)")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(36)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/64 h", "0/320 h"])
        card = lambda id: page.locator(f'[data-course-id="{id}"]')
        card("PD1047").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["96 h"])
        expect(page.locator(".hours-breakdown dt")).to_have_text(["Prática de estágio"])
        for id in ["PC0141", "PC0142", "PC0143", "PC0144", "PC0145"]:
            expect(card(id)).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("TCC0004").click()
        expect(page.locator("#detail")).to_contain_text("O TCC é anual")
        expect(card("PB0212")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("EXT0125").click()
        expect(page.locator("#detail")).to_contain_text("Comunidades de Saberes")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(63)
        expect(page.locator("#free-optative")).to_have_count(0)
        page.locator(".optative-choice").filter(has_text="Escrita Acadêmica").click()
        expect(page.locator(".hours-breakdown dt")).to_have_text(["Aulas", "Prática"])
        expect(page.locator(".hours-breakdown dd")).to_have_text(["32 h", "32 h"])
        page.locator("#close").click()
        if width == 1440:
            required = page.locator(".term [data-course-id]").evaluate_all("nodes => nodes.map(c => c.dataset.courseId)")
            opts = [{"id": "opt-" + id, "name": name, "hours": 64, "semester": 8} for id, name in [
                ("PB0194", "Introdução à Análise de Dados Educacionais"), ("PB0195", "Escrita Acadêmica"),
                ("PB0196", "Avaliação do Ensino e da Aprendizagem"), ("PB0197", "Pedagogia Organizacional"),
                ("PB0198", "Fundamentos e Práticas do Planejamento Educacional"), ("PB0199", "Fundamentos da Gestão Educacional"),
                ("PB0200", "Ética Fundamental e Profissional"), ("PB0201", "Planejamento e Avaliação dos Sistemas Educacionais"),
            ]]
            for ext, total in [(319, 3199), (320, 3200)]:
                page.evaluate("""x=>localStorage.setItem("ufcPlanner:pedagogia-diurno:2026.2:PlanV1",JSON.stringify(x))""",
                              {"done": required + [x["id"] for x in opts], "optatives": opts, "hours": {"PEDDN0003": 64, "EXT0125": ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{total} de 3200 h curriculares")
                if ext == 319:
                    expect(page.locator("#percent")).not_to_have_text("100%")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=pedagogia")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=direito-noturno")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/pedagogia-diurno-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Pedagogia diurna: estágios, TCC anual, extensão e optativas em {width}px")
    browser.close()
