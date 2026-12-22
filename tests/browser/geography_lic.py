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
        page.get_by_role("searchbox",name="Nome do curso").fill("geografia licenciatura")
        link=page.get_by_role("link",name="Geografia (Licenciatura)",exact=True)
        assert "geografia-licenciatura.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button",name="Não",exact=True).click()
        banner=page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Geografia (Licenciatura)")
        assert "geografia-licenciatura.svg" in banner.evaluate("el=>getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth")==width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/96 h","0/224 h"])
        card=lambda key:page.locator(f'[data-course-id="{key}"]')
        card("CJ0133").click()
        expect(card("CG0500")).to_have_class(re.compile("pending-prereq"))
        expect(card("CJ0070")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("CJ0130").click()
        expect(page.locator("#detail")).to_contain_text("defesa pública")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(47)
        expect(page.locator("#free-optative")).to_contain_text("0 / 128 h")
        page.locator(".optative-choice").filter(has_text="Cartografia Digital").click()
        expect(page.locator("#detail")).to_contain_text("Cartografia (pendente)")
        page.locator("#close").click()
        if width==1440:
            required=page.locator(".term [data-course-id]").evaluate_all("cards=>cards.map(c=>c.dataset.courseId)")
            assert len(required)==40
            listed=["CJ0139","CJ0143"]
            opts=[{"id":"opt-"+key,"name":key,"hours":64,"semester":8} for key in listed]
            opts+=[{"id":"free-test","name":"Livre","hours":64,"semester":8,"free":True}]
            def seed(ext):
                page.evaluate("""plan=>localStorage.setItem(
                    "ufcPlanner:geografia-licenciatura:2024.1:PlanV1",JSON.stringify(plan))""",
                    {"done":required+[i["id"] for i in opts],"optatives":opts,
                     "hours":{"GEOG0002":96,"EXT0051":ext}})
                page.reload()
            seed(223)
            expect(card("EXT0051").locator(".tag")).to_have_text("223/224 h")
            expect(page.locator("#percent")).to_have_attribute("title","3199 de 3200 h curriculares")
            seed(224)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3200 h")
        banner.screenshot(path=f"/tmp/geografia-licenciatura-{width}.png")
        assert not errors,errors
        page.close()
        print(f"Geografia licenciatura: arte, pré-requisitos, TCC e extensão em {width}px")
    browser.close()
