import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width":width, "height":900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("oceanografia")
        link = page.get_by_role("link", name="Oceanografia", exact=True)
        expect(page.locator("#explore-cards .course-choice:visible")).to_have_count(1)
        assert "oceanografia.svg" in link.evaluate("el => getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Oceanografia")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(36)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/116 h","0/184 h","0/100 h"])
        card = lambda id: page.locator(f'[data-course-id="{id}"]')
        card("VE0086").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["32 h","32 h"])
        page.locator("#close").click()
        card("VE0035").click()
        expect(page.locator("#detail")).to_contain_text("embarque supervisionado")
        page.locator("#hours-input").fill("37")
        page.locator("#save-hours").click()
        expect(card("VE0035").locator(".tag")).to_have_text("37/100 h")
        expect(card("OCEA0002").locator(".tag")).to_have_text("0/116 h")
        page.locator("#close").click()
        card("LAB0086").click()
        expect(card("VE0050")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(50)
        expect(page.locator("#free-optative")).to_contain_text("0 / 80 h")
        page.locator(".optative-choice").filter(has_text="Análise e Apresentação de Dados Oceanográficos").click()
        expect(page.locator("#detail")).to_contain_text("Correquisitos")
        expect(page.locator("#detail")).to_contain_text("Oceanografia Física Descritiva")
        page.locator("#close").click()
        if width == 1440:
            required = page.locator(".term [data-course-id]").evaluate_all("nodes => nodes.map(c => c.dataset.courseId)")
            opts = [
                {"id":"opt-"+id, "name":name, "hours":h, "semester":8}
                for id,name,h in [
                    ("AE0367","Navegação I",64),("HLL0077","Libras",64),
                    ("LAB0006","Ecossistemas Aquáticos Continentais",64),("LAB0010","Ecossistemas Marinhos",64),
                    ("CB0693","Equações Diferenciais I",96),("VE0027","Economia Ecológica",48),
                ]
            ] + [{"id":"free-oceanography","name":"Optativa Livre","hours":80,"semester":8,"free":True}]
            for voyage,total in [(99,3199),(100,3200)]:
                page.evaluate("""x=>localStorage.setItem("ufcPlanner:oceanografia:2025.1:PlanV1",JSON.stringify(x))""",
                    {"done":required+[x["id"] for x in opts],"optatives":opts,
                     "hours":{"OCEA0002":116,"EXT0081":184,"VE0035":voyage}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{total} de 3200 h curriculares")
                if voyage==99:
                    expect(page.locator("#percent")).not_to_have_text("100%")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE+"/?curso=ciencias-ambientais")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/oceanografia-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Oceanografia: embarque, extensão, optativas e progresso em {width}px")
    browser.close()
