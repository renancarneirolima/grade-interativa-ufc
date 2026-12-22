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
        page.get_by_role("searchbox", name="Nome do curso").fill("ciencias ambientais")
        link = page.get_by_role("link", name="Ciências Ambientais", exact=True)
        expect(page.locator("#explore-cards .course-choice:visible")).to_have_count(1)
        assert "ciencias-ambientais.svg" in link.evaluate("el => getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Ciências Ambientais")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(36)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/112 h", "0/272 h"])
        card = lambda id: page.locator(f'[data-course-id="{id}"]')
        card("LAB0096").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["32 h","16 h","16 h"])
        page.locator("#close").click()
        card("LAB0028").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["96 h","96 h"])
        expect(page.locator("#detail")).to_contain_text("aprovação do colegiado")
        page.locator("#close").click()
        card("LAB0049").click()
        expect(card("LAB0048")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(42)
        expect(page.locator("#free-optative")).to_contain_text("0 / 128 h")
        page.locator(".optative-choice").filter(has_text="Diagnóstico Ambiental Utilizando Indicadores Químicos").click()
        expect(page.locator("#detail")).to_contain_text("Poluição de Ambientes Aquáticos")
        expect(page.locator("#detail")).to_contain_text("Poluição Atmosférica")
        page.locator("#close").click()
        if width == 1440:
            required = page.locator(".term [data-course-id]").evaluate_all("nodes => nodes.map(c => c.dataset.courseId)")
            opts = [
                {"id":"opt-HLL0077", "name":"Libras", "hours":64, "semester":8},
                {"id":"opt-PC0353", "name":"Educação em Direitos Humanos", "hours":64, "semester":8},
                {"id":"opt-IUV0005", "name":"Diferença e Enfrentamento Profissional", "hours":64, "semester":8},
                {"id":"opt-LAB0035", "name":"Percepção Ambiental", "hours":32, "semester":8},
                {"id":"free-environment", "name":"Optativa Livre", "hours":128, "semester":8, "free":True},
            ]
            for ucee,total in [(271,3199),(272,3200)]:
                page.evaluate("""x=>localStorage.setItem("ufcPlanner:ciencias-ambientais:2025.1:PlanV1",JSON.stringify(x))""",
                    {"done":required+[x["id"] for x in opts],"optatives":opts,"hours":{"CAMB0002":112,"EXT0083":ucee}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title",f"{total} de 3200 h curriculares")
                if ucee==271:
                    expect(page.locator("#percent")).not_to_have_text("100%")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE+"/?curso=ambiental")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/ciencias-ambientais-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Ciências Ambientais: extensão, TCC, estágio e optativas em {width}px")
    browser.close()
