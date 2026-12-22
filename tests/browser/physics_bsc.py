import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser=p.chromium.launch(**chromium_options())
    for width in (320,390,1440):
        page=browser.new_page(viewport={"width":width,"height":850})
        errors=[]
        page.on("pageerror",lambda error: errors.append(str(error)))
        page.goto(BASE+"/")
        page.get_by_role("searchbox",name="Nome do curso").fill("fisica bacharelado")
        choice=page.get_by_role("link",name="Física (Bacharelado)",exact=True)
        assert "fisica-bacharelado.svg" in choice.evaluate("el=>getComputedStyle(el).backgroundImage")
        choice.click()
        page.get_by_role("button",name="Não",exact=True).click()
        banner=page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Física (Bacharelado)")
        assert "fisica-bacharelado.svg" in banner.evaluate("el=>getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth")==width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/64 h","0/320 h"])
        card=lambda key:page.locator(f'[data-course-id="{key}"]')
        card("CD0367").click()
        expect(card("CD0399")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator("#detail")).to_contain_text("Mecânica Quântica I")
        page.locator("#close").click()
        card("CD0401").click()
        expect(page.locator("#detail")).to_contain_text("O PPC também aponta Física Moderna")
        expect(card("CD0389")).to_have_class(re.compile("pending-prereq"))
        expect(card("CD0392")).not_to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(26)
        expect(page.locator("#free-optative")).to_contain_text("0 / 128 h")
        page.locator(".optative-choice").filter(has_text="Relatividade Geral e Cosmologia").click()
        expect(page.locator("#detail")).to_contain_text("Física Matemática I")
        page.locator("#close").click()
        if width==1440:
            regular=page.locator(".term [data-course-id]").evaluate_all("cards=>cards.map(c=>c.dataset.courseId)")
            assert len(regular)==30
            listed=["CD0403","CD0404","CD0405","CD0406","CD0407","CD0408"]
            opts=[{"id":"opt-"+code,"name":code,"hours":64,"semester":8} for code in listed]
            opts+=[{"id":"free-test","name":"Livre","hours":128,"semester":8,"free":True}]
            def seed(drop,ext):
                page.evaluate("""plan=>localStorage.setItem(
                    "ufcPlanner:fisica-bacharelado:2024.1:PlanV1",JSON.stringify(plan))""",
                    {"done":[key for key in regular if key!=drop]+[o["id"] for o in opts],
                     "optatives":opts,"hours":{"FISI0002":64,"EXT0034":ext}})
                page.reload()
            seed("CD0367",320)
            expect(page.locator("#percent")).to_have_attribute("title","3136 de 3200 h curriculares")
            seed(None,319)
            expect(page.locator("#percent")).to_have_attribute("title","3199 de 3200 h curriculares")
            seed(None,320)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3200 h")
        banner.screenshot(path=f"/tmp/fisica-bacharelado-{width}.png")
        assert not errors,errors
        page.close()
        print(f"Física bacharelado: banner, monografia, requisitos e progresso em {width}px")
    browser.close()
