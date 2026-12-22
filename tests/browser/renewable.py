import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 850})
        page.goto(BASE + "/")
        page.get_by_role("searchbox", name="Nome do curso").fill("energias renovaveis")
        page.get_by_role("link", name="Engenharia de Energias Renováveis", exact=True).click()
        page.get_by_role("button", name="Não", exact=True).click()
        expect(page.locator("#planner-banner")).to_have_attribute("data-theme", "renovaveis")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        card = lambda id: page.locator(f'[data-course-id="{id}"]')
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/64 h", "0/160 h"])
        expect(page.locator(".parallel-cards .name")).to_have_text(
            ["Atividades Complementares", "Unidade Curricular Especial de Extensão"]
        )
        card("TE0432").click()
        expect(page.locator("#detail")).to_contain_text("Circuitos Elétricos para Energias Renováveis I")
        expect(card("TE0431")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("EXT0052").click()
        page.locator("#hours-input").fill("40")
        page.locator("#save-hours").click()
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/64 h", "40/160 h"])
        page.locator("#close").click()
        card("TE0423").click()
        expect(page.locator("#detail")).to_contain_text("Atividade anual")
        expect(page.locator("#detail")).to_contain_text("coordenação")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(39)
        page.get_by_role("button", name="Eletrônica de Potência 96 h", exact=True).click()
        expect(page.locator("#detail")).to_contain_text("64 h")
        expect(page.locator("#detail")).to_contain_text("32 h")
        expect(page.locator("#detail")).to_contain_text("Confirme no SIGAA")
        page.locator("#close").click()
        page.locator("#planner-banner").screenshot(path=f"/tmp/renewable-{width}.png")
        page.close()
        print(f"Energias Renováveis: pesquisa, requisitos, horas e banner em {width}px")
    browser.close()
