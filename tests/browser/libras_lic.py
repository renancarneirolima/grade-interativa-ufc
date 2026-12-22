import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "letras-libras-licenciatura"
name = "Letras – Libras (Licenciatura)"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE + "/")
        page.get_by_role("searchbox", name="Nome do curso").fill("libras")
        link = page.get_by_role("link", name=name, exact=True)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text(name)
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(9)
        expect(page.locator(".term [data-course-id]")).to_have_count(34)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/200 h"])
        expect(page.locator(".foot")).to_contain_text("não exige TCC nem tem uma unidade de extensão separada")
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        for ident, required_id in [("HLL0042","HLL0040"),("HLL0043","HLL0041")]:
            card(ident).click()
            expect(card(required_id)).to_have_class(re.compile("pending-prereq"))
            expect(page.locator(".hours-breakdown dt")).to_have_text("Estágio")
            expect(page.locator(".hours-breakdown dd")).to_have_text("96 h")
            page.locator("#close").click()
        card("HLL0002").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["64 h","32 h"])
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(27)
        expect(page.locator("#free-optative")).to_contain_text("0 / 128 h")
        page.locator(".optative-choice").filter(has_text="Oficina de Textos em Libras").click()
        expect(page.locator("#panel")).to_contain_text("não detalha os pré-requisitos")
        expect(page.locator("#panel")).to_contain_text("Sem detalhamento da carga horária.")
        page.locator("#close").click()
        if width == 1440:
            req = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id":"opt-"+k,"name":n,"hours":32,"semester":7} for k,n in [
                ("HLL0016","Português como Segunda Língua I"),("HLL0028","Aquisição de Segunda Língua"),
                ("HLL0030","Produção de Textos Acadêmicos"),("HLL0045","Escrita de Sinais III"),
                ("HLL0047","Oficina de Textos em Libras")]]
            opts.append({"id":"free-libras-complete","name":"Horas de optativas livres","hours":128,"semester":7,"free":True})
            for ac in (199,200):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:letras-libras-licenciatura:2013.2:PlanV1",JSON.stringify(x))""",
                    {"done":req+[x["id"] for x in opts],"optatives":opts,"hours":{"LLB0001":ac}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{2688+ac} de 2888 h curriculares")
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("2888 h")
            page.goto(BASE + "/?curso=letras-portugues-italiano")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/letras-libras-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Letras Libras: estágios, PCC, optativas e progresso em {width}px")
    browser.close()
