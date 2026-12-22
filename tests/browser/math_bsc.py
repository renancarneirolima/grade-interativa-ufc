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
        page.get_by_role("searchbox",name="Nome do curso").fill("matematica bacharelado")
        link=page.get_by_role("link",name="Matemática (Bacharelado)",exact=True)
        assert "matematica-bacharelado.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button",name="Não",exact=True).click()
        banner=page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Matemática (Bacharelado)")
        assert banner.locator("h1").inner_text().splitlines()==["Matemática","(Bacharelado)"]
        assert "matematica-bacharelado.svg" in banner.evaluate("el=>getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth")==width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/128 h","0/278 h"])
        expect(page.locator(".term [data-course-id]")).to_have_count(24)
        card=lambda key:page.locator(f'[data-course-id="{key}"]')
        card("MAT0002").click()
        expect(page.locator("#detail")).to_contain_text("O TCC não é obrigatório")
        page.locator("#close").click()
        card("CB0614").click()
        expect(card("CB0613")).to_have_class(re.compile("pending-prereq"))
        expect(card("CB0710")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(34)
        expect(page.locator("#free-optative")).to_contain_text("0 / 96 h")
        page.locator(".optative-choice").filter(has_text="Análise Complexa").click()
        expect(page.locator("#detail")).to_contain_text("Variável Complexa (pendente)")
        expect(page.locator("#detail")).to_contain_text("Análise I (pendente)")
        page.locator("#close").click()
        if width==1440:
            required=page.locator(".term [data-course-id]").evaluate_all("cards=>cards.map(c=>c.dataset.courseId)")
            opts=[{"id":"opt-"+key,"name":key,"hours":hrs,"semester":8} for key,hrs in (("CB0646",96),("CB0804",96),("CC0263",64))]
            opts+=[{"id":"free-test","name":"Livre","hours":96,"semester":8,"free":True}]
            def seed(ext):
                page.evaluate("""plan=>localStorage.setItem(
                    "ufcPlanner:matematica-bacharelado:2024.1:PlanV1",JSON.stringify(plan))""",
                    {"done":required+[i["id"] for i in opts],"optatives":opts,
                     "hours":{"MAT0002":128,"EXT0041":ext}})
                page.reload()
            seed(277)
            expect(card("EXT0041").locator(".tag")).to_have_text("277/278 h")
            expect(page.locator("#percent")).to_have_attribute("title","2773 de 2774 h curriculares")
            seed(278)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("2774 h")
        banner.screenshot(path=f"/tmp/math-bsc-{width}.png")
        assert not errors,errors
        page.close()
        print(f"Matemática bacharelado: optativas, requisitos, TCC opcional e extensão em {width}px")
    browser.close()
