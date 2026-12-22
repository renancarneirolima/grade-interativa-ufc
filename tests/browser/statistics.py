import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page=browser.new_page(viewport={"width":width,"height":850})
        errs=[]
        page.on("pageerror",lambda error:errs.append(str(error)))
        page.goto(BASE+"/")
        page.get_by_role("searchbox",name="Nome do curso").fill("estatistica")
        link=page.get_by_role("link",name="Estatística",exact=True)
        assert "estatistica.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button",name="Não",exact=True).click()
        banner=page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Estatística")
        assert "estatistica.svg" in banner.evaluate("el=>getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth")==width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/128 h","0/112 h"])
        expect(page.locator(".term[data-semester='7'] .term-title span")).to_have_text("208 h")
        expect(page.locator(".term[data-semester='8'] .term-title span")).to_have_text("96 h")
        card=lambda key: page.locator(f'[data-course-id="{key}"]')
        card("CC0357").click()
        expect(page.locator("#detail")).to_contain_text("Estágio Supervisionado I")
        expect(card("CC0354")).to_have_class(re.compile("pending-prereq"))
        expect(card("CC0355")).not_to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(40)
        expect(page.locator("#free-optative")).to_contain_text("0 / 224 h")
        page.locator("#close").click()
        if width==1440:
            stage=["CC0354","CC0357"]
            monog=["CC0355","CC0358"]
            regular=page.locator(".term [data-course-id]").evaluate_all("cards => cards.map(el=>el.dataset.courseId)")
            required=[key for key in regular if key not in stage+monog]
            assert len(required)==24
            listed=["CC0263","CC0298","CC0228","CC0278","CC0302","CC0303"]
            items=[{"id":"opt-"+key,"name":key,"hours":64,"semester":8} for key in listed]
            items+=[{"id":"free-test","name":"Livre","hours":224,"semester":8,"free":True}]
            def seed(finals):
                page.evaluate("""plan=>localStorage.setItem(
                    "ufcPlanner:estatistica:2023.1:PlanV1",JSON.stringify(plan))""",
                    {"done":required+finals+[c["id"] for c in items],"optatives":items,
                     "hours":{"EST0002":128,"EXT0013":112}})
                page.reload()
            seed([])
            expect(page.locator("#percent")).to_have_attribute("title","2816 de 3008 h curriculares")
            seed([stage[0],monog[0]])
            expect(page.locator("#track-status")).to_have_text("Conclusão do curso: Estágio: 96/192 h ou Monografia: 96/192 h.")
            expect(page.locator("#percent")).to_have_attribute("title","2912 de 3008 h curriculares")
            seed([stage[1],monog[0]])
            expect(page.locator("#percent")).to_have_attribute("title","2912 de 3008 h curriculares")
            for finals in (stage,monog,stage+monog):
                seed(finals)
                expect(page.locator("#percent")).to_have_text("100%")
                expect(page.locator("#percent")).to_have_attribute("title","3008 de 3008 h curriculares")
                expect(page.locator("#hours")).to_have_text("3200 h" if len(finals)==4 else "3008 h")
        banner.screenshot(path=f"/tmp/estatistica-{width}.png")
        assert not errs, errs
        page.close()
        print(f"Estatística: extensão, duas opções de conclusão e banner em {width}px")
    browser.close()
