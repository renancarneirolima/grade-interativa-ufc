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
        page.get_by_role("searchbox",name="Nome do curso").fill("geologia")
        link=page.get_by_role("link",name="Geologia",exact=True)
        assert "geologia.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button",name="Não",exact=True).click()
        banner=page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Geologia")
        assert "geologia.svg" in banner.evaluate("el=>getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth")==width
        expect(page.locator(".term")).to_have_count(10)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/64 h","0/152 h"])
        card=lambda key:page.locator(f'[data-course-id="{key}"]')
        card("CG0592").click()
        expect(page.locator("#detail")).to_contain_text("Correquisitos")
        expect(page.locator("#detail")).to_contain_text("Introdução à Geologia")
        expect(page.locator(".hours-breakdown dt")).to_have_text("Campo")
        expect(page.locator(".hours-breakdown dd")).to_have_text("32 h")
        page.locator("#close").click()
        card("CG0517").click()
        expect(card("CG0515")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator("#detail")).to_contain_text("Prática de Campo em Mineralogia")
        expect(page.locator("#detail")).to_contain_text("Prática de Laboratório em Mineralogia e Cristalografia")
        page.locator("#close").click()
        card("CG0614").click()
        expect(page.locator("#detail")).to_contain_text("Geotectônica")
        expect(page.locator("#detail")).to_contain_text("Extensão do TCC")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(41)
        expect(page.locator("#free-optative")).to_contain_text("0 / 192 h")
        page.locator(".optative-choice").filter(has_text="Geofísica do Petróleo").click()
        expect(page.locator("#detail")).to_contain_text("Geologia do Petróleo (pendente)")
        page.locator("#close").click()
        if width==1440:
            required=page.locator(".term [data-course-id]").evaluate_all("cards=>cards.map(c=>c.dataset.courseId)")
            assert len(required)==58
            opts=[{"id":"opt-"+key,"name":key,"hours":64,"semester":10} for key in ("CG0661","CG0777")]
            opts+=[{"id":"free-test","name":"Livre","hours":128,"semester":10,"free":True}]
            def seed(ext):
                page.evaluate("""plan=>localStorage.setItem(
                    "ufcPlanner:geologia:2024.1:PlanV1",JSON.stringify(plan))""",
                    {"done":required+[i["id"] for i in opts],"optatives":opts,
                     "hours":{"GEOL0002":64,"EXT0040":ext}})
                page.reload()
            seed(151)
            expect(card("EXT0040").locator(".tag")).to_have_text("151/152 h")
            expect(page.locator("#percent")).to_have_attribute("title","4023 de 4024 h curriculares")
            seed(152)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("4024 h")
        banner.screenshot(path=f"/tmp/geologia-{width}.png")
        assert not errors,errors
        page.close()
        print(f"Geologia: campo, correquisitos, TCC e extensão em {width}px")
    browser.close()
