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
        page.get_by_role("searchbox", name="Nome do curso").fill("direito noturno")
        link = page.get_by_role("link", name="Direito (Noturno)", exact=True)
        expect(page.locator("#explore-cards .course-choice:visible")).to_have_count(1)
        assert "direito-noturno.svg" in link.evaluate("el => getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Direito (Noturno)")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(10)
        expect(page.locator(".term [data-course-id]")).to_have_count(47)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/320 h"])
        card = lambda id: page.locator(f'[data-course-id="{id}"]')
        card("DD0137").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["160 h"])
        expect(page.locator("#detail")).to_contain_text("Núcleo de Prática Jurídica")
        expect(card("DD0114")).to_have_class(re.compile("pending-prereq"))
        expect(card("DD0110")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("DD0139").click()
        expect(card("DD0135")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(50)
        expect(page.locator(".optative-choice").filter(has_text="Direito da Criança e do Adolescente")).to_have_count(1)
        expect(page.locator("#free-optative")).to_have_count(0)
        page.locator(".optative-choice").filter(has_text="Criminologia").click()
        expect(page.locator("#detail")).to_contain_text("Sociologia Geral e Jurídica")
        expect(page.locator("#detail")).to_contain_text("Antropologia Geral e Jurídica")
        page.locator("#close").click()
        if width == 1440:
            required = page.locator(".term [data-course-id]").evaluate_all("nodes => nodes.map(c => c.dataset.courseId)")
            opts = [
                {"id":"opt-"+id,"name":name,"hours":h,"semester":10}
                for id,name,h in [
                    ("DB0103","Direito Ambiental",64),("DB0104","Direito Agrário",64),
                    ("DB0108","Direito Eleitoral",64),("DB0114","Criminologia",64),
                    ("DB0116","Direito Penitenciário",64),("DB0117","Direito Municipal e Urbanístico",64),
                    ("DD0140","Técnica do Processo Legislativo",32),
                ]
            ]
            for ac,total in [(319,3711),(320,3712)]:
                page.evaluate("""x=>localStorage.setItem("ufcPlanner:direito-noturno:2007.1:PlanV1",JSON.stringify(x))""",
                    {"done":required+[x["id"] for x in opts],"optatives":opts,"hours":{"DIR0001":ac}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{total} de 3712 h curriculares")
                if ac==319:
                    expect(page.locator("#percent")).not_to_have_text("100%")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE+"/?curso=direito")
            expect(page.locator("#hours")).to_have_text("0 h")
            page.goto(BASE+"/?curso=direito-noturno")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE+"/?curso=oceanografia")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/direito-noturno-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Direito noturno: estágios, monografia, optativas e progresso em {width}px")
    browser.close()
