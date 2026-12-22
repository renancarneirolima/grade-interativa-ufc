import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "musica"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("musica")
        link = page.get_by_role("link", name="Música (Licenciatura)", exact=True)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Música (Licenciatura)")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(41)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/100 h", "0/200 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("ICA3479").click()
        expect(card("ICA3473")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text(["32 h", "18 h"])
        page.locator("#close").click()
        card("ICA3496").click()
        for req in ("ICA3491", "ICA3486"):
            expect(card(req)).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(100)
        expect(page.locator(".elective-groups dd")).to_have_text(["0 / 76 h", "0 / 536 h"])
        expect(page.locator("#free-optative")).to_contain_text("0 / 128 h")
        page.locator(".optative-choice").get_by_text("Canto Lírico I", exact=True).click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["14 h", "40 h", "10 h"])
        page.locator("#close").click()
        if width == 1440:
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id":"opt-"+k,"name":"Optativa","hours":h,"semester":8} for k,h in (
                ("tecnologiasdigitaiseeducacaomusical",64),("ritmicaecorporalidade",32),
                ("abordagensterapeuticasnaexperienciasonora",64),("ancestralidadesempraticaspercussivas",64),
                ("aprendizagemmusicalcompartilhada",64),("arranjomusical",64),("batuquenaculturapopular",64),
                ("cantocoraleformacaohumana",64),("etnomusicologia",64),("cantoliricoi",64))]
            for hours, ext, expected in ((33,200,3199),(34,199,3199),(34,200,3200)):
                optatives = opts + [{"id":"free-musica-nucleo-ii","name":"Optativa de Outro Curso","hours":64,
                                     "semester":8,"free":True,"groupHours":{"nucleo-2":hours}}]
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:musica:2026.1:PlanV1",JSON.stringify(x))""",
                    {"done":reqs+[x["id"] for x in optatives],"optatives":optatives,
                     "hours":{"ICA3503":100,"EXT0101":ext}})
                page.reload()
                expect(page.locator(".parallel-cards .tag")).to_have_text(["100/100 h",f"{ext}/200 h"])
                expect(page.locator("#percent")).to_have_attribute("title", f"{expected} de 3200 h curriculares")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=jornalismo")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/musica-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Música: estágios, núcleos optativos e extensão em {width}px")
    browser.close()
