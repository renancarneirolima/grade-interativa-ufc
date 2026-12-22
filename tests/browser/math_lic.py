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
        page.get_by_role("searchbox",name="Nome do curso").fill("matematica licenciatura")
        link=page.get_by_role("link",name="Matemática (Licenciatura)",exact=True)
        assert "matematica-licenciatura.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button",name="Não",exact=True).click()
        banner=page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Matemática (Licenciatura)")
        assert "matematica-licenciatura.svg" in banner.evaluate("el=>getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth")==width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(30)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/80 h","0/320 h"])
        card=lambda key:page.locator(f'[data-course-id="{key}"]')
        card("CB0600").click()
        expect(card("PB0090")).to_have_class(re.compile("pending-prereq"))
        expect(card("PC0208")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text("200 h")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(22)
        expect(page.locator("#free-optative")).to_contain_text("0 / 64 h")
        expect(page.locator(".elective-groups dt")).to_have_text(["Matemática e Ciências","Formação Pedagógica"])
        page.locator(".optative-choice").filter(has_text="Informática na Educação").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["32 h","32 h"])
        expect(page.locator("#detail")).to_contain_text("Formação Pedagógica")
        expect(page.locator("#elective-hours-ped")).to_have_count(0)
        page.locator("#close").click()
        if width==1440:
            required=page.locator(".term [data-course-id]").evaluate_all("cards=>cards.map(c=>c.dataset.courseId)")
            official={"id":"opt-CB0656","name":"Matemática Financeira","hours":96,"semester":8}
            def seed(ext,selection):
                page.evaluate("""plan=>localStorage.setItem(
                    "ufcPlanner:matematica-licenciatura:2024.1:PlanV1",JSON.stringify(plan))""",
                    {"done":required+[i["id"] for i in selection],"optatives":selection,
                     "hours":{"MAT0003":80,"EXT0049":ext}})
                page.reload()
            seed(320,[official,{"id":"free-unapproved","name":"Livre sem validação","hours":64,"semester":8,"free":True}])
            expect(page.locator("#hours")).to_have_text("3200 h")
            expect(page.locator("#percent")).to_have_attribute("title","3136 de 3200 h curriculares")
            seed(320,[official])
            page.locator("#optatives").click()
            page.locator("#free-optative").click()
            page.locator("#free-name").fill("Educação Validada")
            page.locator("#free-hours").fill("64")
            page.locator("#continue-free").click()
            page.locator("#elective-hours-mat").fill("32")
            page.locator("#elective-hours-ped").fill("64")
            dialogs=[]
            def dismissed(dialog):
                dialogs.append(dialog.message)
                dialog.dismiss()
            page.once("dialog",dismissed)
            page.locator("#confirm-optative").click()
            assert dialogs and "no máximo 64 h" in dialogs[0]
            page.locator("#elective-hours-mat").fill("0")
            page.locator("#optative-semester").select_option("8")
            page.locator("#confirm-optative").click()
            free=page.locator('.term [data-course-id^="free-"]')
            expect(free).to_have_count(1)
            free.click()
            page.locator("#toggle").click()
            page.locator("#close").click()
            page.reload()
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3200 h")
            page.locator("#optatives").click()
            expect(page.locator(".elective-groups dd")).to_have_text(["96 / 96 h","64 / 64 h"])
            page.locator("#close").click()
            # A split counts once and respects the missing hour in extension.
            seed(319,[{"id":"opt-CB0678","name":"Elementos de Topologia","hours":64,"semester":8},
                      {"id":"opt-PC0353","name":"Educação em Direitos Humanos","hours":64,"semester":8},
                      {"id":"free-split","name":"Livre classificada","hours":64,"semester":8,"free":True,
                       "groupHours":{"mat":32,"ped":32}}])
            expect(page.locator("#percent")).to_have_attribute("title","3199 de 3200 h curriculares")
        banner.screenshot(path=f"/tmp/math-lic-{width}.png")
        assert not errors,errors
        page.close()
        print(f"Matemática licenciatura: estágios, grupos e extensão em {width}px")
    browser.close()
