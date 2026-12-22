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
        page.get_by_role("searchbox",name="Nome do curso").fill("fisica licenciatura")
        link=page.get_by_role("link",name="Física (Licenciatura)",exact=True)
        assert "fisica-licenciatura.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button",name="Não",exact=True).click()
        banner=page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Física (Licenciatura)")
        assert "fisica-licenciatura.svg" in banner.evaluate("el=>getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth")==width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/195 h","0/331 h"])
        card=lambda key:page.locator(f'[data-course-id="{key}"]')
        card("CD0391").click()
        expect(page.locator("#detail")).to_contain_text("Física II ou Cálculo Diferencial e Integral II")
        page.locator("#close").click()
        card("CD0506").click()
        expect(page.locator("#detail")).to_contain_text("Correquisitos")
        expect(page.locator("#detail")).to_contain_text("Física I")
        page.locator("#close").click()
        extension=card("EXT0103")
        extension.click()
        page.locator("#hours-input").fill("75")
        page.locator("#save-hours").click()
        expect(extension.locator(".tag")).to_have_text("75/331 h")
        page.locator("#extension-optatives").click()
        expect(page.locator(".optative-choice:visible")).to_have_count(4)
        expect(page.locator("#free-optative")).to_contain_text("0 / 64 h")
        page.locator("#close").click()
        if width==1440:
            required=page.locator(".term [data-course-id]").evaluate_all("cards=>cards.map(c=>c.dataset.courseId)")
            assert len(required)==39
            ext=["CD0427","CD0428","CD0429"]
            ordinary=["PC0353","PD0071"]
            def seed(ext_ids,manual):
                opts=[{"id":"opt-"+key,"name":key,"hours":64,"semester":8} for key in ext_ids+ordinary]
                opts+=[{"id":"free-test","name":"Livre","hours":64,"semester":8,"free":True}]
                page.evaluate("""plan=>localStorage.setItem(
                    "ufcPlanner:fisica-licenciatura:2026.1:PlanV1",JSON.stringify(plan))""",
                    {"done":required+[o["id"] for o in opts],"optatives":opts,
                     "hours":{"FISICA0002":195,"EXT0103":manual}})
                page.reload()
            seed(ext[:1],270)
            expect(extension.locator(".tag")).to_have_text("330/331 h")
            expect(page.locator("#percent")).to_have_attribute("title","3309 de 3310 h curriculares")
            seed(ext,151)
            expect(extension.locator(".tag")).to_have_text("331/331 h")
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3322 h")
            extension.click()
            expect(page.locator("#hours-input")).to_have_value("151")
            page.locator("#close").click()
            seed([],331)
            expect(page.locator("#hours")).to_have_text("3310 h")
            expect(page.locator("#percent")).to_have_text("100%")
        banner.screenshot(path=f"/tmp/fisica-licenciatura-{width}.png")
        assert not errors,errors
        page.close()
        print(f"Física licenciatura: arte, correquisitos e extensão combinada em {width}px")
    browser.close()
