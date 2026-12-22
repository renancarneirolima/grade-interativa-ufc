import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width":width,"height":850})
        errors=[]
        page.on("pageerror", lambda err: errors.append(str(err)))
        page.goto(BASE+"/")
        search=page.get_by_role("searchbox",name="Nome do curso")
        search.fill("ciencias biologicas")
        expect(page.locator("#explore-cards .course-choice:visible")).to_have_count(2)
        search.fill("ciencias biologicas licenciatura")
        choice=page.get_by_role("link",name="Ciências Biológicas (Licenciatura)",exact=True)
        assert "ciencias-biologicas-licenciatura.svg" in choice.evaluate("el => getComputedStyle(el).backgroundImage")
        choice.click()
        page.get_by_role("button",name="Não",exact=True).click()
        banner=page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Ciências Biológicas (Licenciatura)")
        assert "ciencias-biologicas-licenciatura.svg" in banner.evaluate("el => getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth")==width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/80 h","0/196 h","0/40 h"])
        card=lambda key:page.locator(f'[data-course-id="{key}"]')
        card("BIO0004").click()
        page.locator("#hours-input").fill("32")
        page.locator("#save-hours").click()
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/80 h","0/196 h","32/40 h"])
        page.locator("#close").click()
        card("CH0012").click()
        expect(card("CH0875")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("CH0028").click()
        expect(page.locator("#detail")).to_contain_text("400 h de estágio obrigatório")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(38)
        expect(page.locator("#free-optative")).to_contain_text("0 / 96 h")
        page.locator(".optative-choice").filter(has_text="Micropaleontologia").click()
        expect(page.locator("#detail")).to_contain_text("Paleontologia")
        page.locator("#close").click()
        if width==1440:
            required=page.locator(".term [data-course-id]").evaluate_all("cards=>cards.map(c=>c.dataset.courseId)")
            assert len(required)==48
            def seed(second, free):
                page.evaluate("""plan=>localStorage.setItem(
                    "ufcPlanner:ciencias-biologicas-licenciatura:2026.2:PlanV1",JSON.stringify(plan))""",
                    {"done":required+["opt-CH0011","free-test"],
                     "optatives":[{"id":"opt-CH0011","name":"Métodos","hours":32,"semester":8},
                                  {"id":"free-test","name":"Livre","hours":free,"semester":8,"free":True}],
                     "hours":{"BIO0003":80,"BIO0004":second,"EXT0105":196}})
                page.reload()
            seed(0,96)
            expect(page.locator("#percent")).to_have_attribute("title","3348 de 3388 h curriculares")
            seed(40,96)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3388 h")
            page.goto(BASE+"/?curso=ciencias-biologicas-bacharelado")
            page.get_by_role("button",name="Não",exact=True).click()
            expect(page.locator(".parallel-cards .tag")).to_have_text(["0/190 h","0/186 h"])
            page.goto(BASE+"/?curso=ciencias-biologicas-licenciatura")
            expect(page.locator("#percent")).to_have_text("100%")
        banner.screenshot(path=f"/tmp/biology-lic-{width}.png")
        assert not errors,errors
        page.close()
        print(f"Biológicas licenciatura: arte, graus separados, estágio e progresso em {width}px")
    browser.close()
