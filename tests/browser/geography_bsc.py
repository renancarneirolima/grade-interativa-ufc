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
        page.get_by_role("searchbox",name="Nome do curso").fill("geografia bacharelado")
        link=page.get_by_role("link",name="Geografia (Bacharelado)",exact=True)
        assert "geografia-bacharelado.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button",name="Não",exact=True).click()
        banner=page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Geografia (Bacharelado)")
        assert "geografia-bacharelado.svg" in banner.evaluate("el=>getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth")==width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/96 h","0/208 h"])
        card=lambda key:page.locator(f'[data-course-id="{key}"]')
        card("TC0703").click()
        expect(card("CJ0060")).to_have_class(re.compile("pending-prereq"))
        expect(card("CJ0065")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("CJ0122").click()
        expect(page.locator("#detail")).to_contain_text("regime anual")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(50)
        expect(page.locator("#free-optative")).to_contain_text("0 / 192 h")
        page.locator(".optative-choice").filter(has_text="Geografia e Ensino II").click()
        expect(page.locator("#detail")).to_contain_text("Geografia e Ensino I")
        page.locator("#close").click()
        if width==1440:
            required=page.locator(".term [data-course-id]").evaluate_all("cards=>cards.map(c=>c.dataset.courseId)")
            assert len(required)==38
            listed=["CJ0138","CJ0139","CJ0143"]
            opts=[{"id":"opt-"+key,"name":key,"hours":64,"semester":8} for key in listed]
            opts+=[{"id":"free-test","name":"Livre","hours":192,"semester":8,"free":True}]
            def seed(ext):
                page.evaluate("""plan=>localStorage.setItem(
                    "ufcPlanner:geografia-bacharelado:2023.2:PlanV1",JSON.stringify(plan))""",
                    {"done":required+[i["id"] for i in opts],"optatives":opts,
                     "hours":{"GEOG0002":96,"EXT0027":ext}})
                page.reload()
            seed(207)
            expect(card("EXT0027").locator(".tag")).to_have_text("207/208 h")
            expect(page.locator("#percent")).to_have_attribute("title","3263 de 3264 h curriculares")
            seed(208)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3264 h")
        banner.screenshot(path=f"/tmp/geografia-bacharelado-{width}.png")
        assert not errors,errors
        page.close()
        print(f"Geografia bacharelado: arte, pré-requisitos, TCC e extensão em {width}px")
    browser.close()
