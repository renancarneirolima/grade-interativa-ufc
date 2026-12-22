import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "letras-portugues-espanhol"
name = "Letras – Português e Espanhol"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE + "/")
        page.get_by_role("searchbox", name="Nome do curso").fill("portugues espanhol")
        link = page.get_by_role("link", name=name, exact=True)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text(name)
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(10)
        expect(page.locator(".term [data-course-id]")).to_have_count(48)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/100 h", "0/285 h"])
        expect(page.locator(".term").get_by_text("Trabalho de Conclusão", exact=False)).to_have_count(0)
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        for ident, required_id, hours in [("HC0239","HC0929",32),("HC0241","HC0240",96),("HG0075","HG0074",96)]:
            card(ident).click()
            expect(card(required_id)).to_have_class(re.compile("pending-prereq"))
            expect(page.locator(".hours-breakdown dd")).to_have_text(f"{hours} h")
            page.locator("#close").click()
        card("HB0009").click()
        expect(card("HB0038")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator("#panel")).to_contain_text("Confirme a equivalência")
        page.locator("#close").click()
        card("HB0038").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["48 h","10 h","6 h"])
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(96)
        expect(page.locator("#free-optative")).to_contain_text("0 / 128 h")
        page.locator(".optative-choice").filter(has_text="Literatura Cearense").click()
        expect(page.locator("#panel")).to_contain_text("pré-requisitos de outra estrutura")
        page.locator("#close").click()
        if width == 1440:
            req = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id":"opt-"+k,"name":n,"hours":64,"semester":7} for k,n in [
                ("HB0008","Semântica"),("HB0014","Sociolinguística"),("HB0015","Psicolinguística"),
                ("HB0016","Análise do Discurso"),("HB0017","Semiótica Discursiva")]]
            opts.append({"id":"free-es-complete","name":"Horas de optativas livres","hours":128,"semester":7,"free":True})
            for ext in (284,285):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:letras-portugues-espanhol:2024.2:PlanV1",JSON.stringify(x))""",
                    {"done":req+[x["id"] for x in opts],"optatives":opts,"hours":{"LES0002":100,"EXT0073":ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{3684+ext} de 3969 h curriculares")
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3969 h")
            page.goto(BASE + "/?curso=letras-espanhol")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/letras-es-dupla-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Letras – Português e Espanhol: estágio, extensão, cargas, optativas e progresso em {width}px")
    browser.close()
