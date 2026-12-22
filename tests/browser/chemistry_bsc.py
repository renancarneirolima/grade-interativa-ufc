import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser=p.chromium.launch(**chromium_options())
    for width in (320,390,1440):
        page=browser.new_page(viewport={"width":width,"height":850})
        errors=[]
        page.on("pageerror",lambda error:errors.append(str(error)))
        page.goto(BASE+"/")
        page.get_by_role("searchbox",name="Nome do curso").fill("quimica bacharelado")
        link=page.get_by_role("link",name="Química (Bacharelado)",exact=True)
        assert "quimica-bacharelado.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button",name="Não",exact=True).click()
        banner=page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Química (Bacharelado)")
        assert banner.locator("h1").inner_text().splitlines()==["Química","(Bacharelado)"]
        assert "quimica-bacharelado.svg" in banner.evaluate("el=>getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth")==width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(35)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/32 h","0/324 h"])
        card=lambda key:page.locator(f'[data-course-id="{key}"]')
        card("CF0670").click()
        expect(card("CF0702")).to_have_class(re.compile("pending-prereq"))
        expect(card("CF0658")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text("160 h")
        expect(page.locator("#detail")).to_contain_text("defesa pública da monografia")
        page.locator("#close").click()
        card("CE0980").click()
        expect(page.locator(".hours-breakdown dt")).to_have_text("Laboratório")
        expect(page.locator(".hours-breakdown dd")).to_have_text("64 h")
        expect(page.locator("#detail")).to_contain_text("Introdução ao Tratamento de Dados Experimentais")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(34)
        expect(page.locator("#free-optative")).to_contain_text("0 / 128 h")
        page.locator(".optative-choice").filter(has_text="Bioquímica Geral").click()
        expect(page.locator("#detail")).to_contain_text("Físico-Química Teórica I (pendente)")
        expect(page.locator("#detail")).to_contain_text("pré-requisito de outra matriz")
        page.locator("#close").click()
        if width==1440:
            required=page.locator(".term [data-course-id]").evaluate_all("cards=>cards.map(c=>c.dataset.courseId)")
            opts=[{"id":"opt-"+key,"name":key,"hours":hrs,"semester":8} for key,hrs in (("CF0892",32),("AJ0043",64),("EE0115",64))]
            opts+=[{"id":"free-test","name":"Livre","hours":128,"semester":8,"free":True}]
            def seed(ext):
                page.evaluate("""plan=>localStorage.setItem(
                    "ufcPlanner:quimica-bacharelado:2024.1:PlanV1",JSON.stringify(plan))""",
                    {"done":required+[i["id"] for i in opts],"optatives":opts,
                     "hours":{"QUI0003":32,"EXT0133":ext}})
                page.reload()
            seed(323)
            expect(card("EXT0133").locator(".tag")).to_have_text("323/324 h")
            expect(page.locator("#percent")).to_have_attribute("title","3235 de 3236 h curriculares")
            seed(324)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3236 h")
            page.goto(BASE+"/?curso=quimica")
            expect(page.locator("#planner-title")).to_have_text("Engenharia Química")
            expect(page.locator("#hours")).to_have_text("0 h")
            page.goto(BASE+"/?curso=quimica-bacharelado")
            expect(page.locator("#percent")).to_have_text("100%")
        banner.screenshot(path=f"/tmp/chemistry-bsc-{width}.png")
        assert not errors,errors
        page.close()
        print(f"Química bacharelado: estágio, pré-requisitos, extensão e isolamento em {width}px")
    browser.close()
