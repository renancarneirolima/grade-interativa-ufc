import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width":width,"height":900})
        errors = []
        page.on("pageerror",lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox",name="Nome do curso").fill("odontologia")
        link = page.get_by_role("link",name="Odontologia",exact=True)
        expect(page.locator("#explore-cards .course-choice:visible")).to_have_count(1)
        assert "odontologia.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button",name="Não",exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Odontologia")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(10)
        expect(page.locator(".term [data-course-id]")).to_have_count(46)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/88 h", "0/142 h"])
        card = lambda id: page.locator(f'[data-course-id="{id}"]')
        card("SJ0016").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["32 h","112 h","16 h"])
        expect(card("SK0003")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("SJ0007").click()
        expect(page.locator("#detail")).to_contain_text("Farmacologia II")
        expect(page.locator("#detail")).to_contain_text("Pré-Clínica de Diagnóstico")
        page.locator("#close").click()
        card("SJ0838").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["160 h"])
        expect(page.locator(".hours-breakdown")).to_contain_text("Prática de estágio")
        page.locator("#close").click()
        card("SJ0028").click()
        expect(card("SJ0024")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(19)
        expect(page.locator("#free-optative")).to_have_count(0)
        page.locator(".optative-choice").filter(has_text="Estomatologia e Oncologia Oral").click()
        expect(page.locator("#detail")).to_contain_text("Pré-Clínica de Diagnóstico")
        page.locator("#close").click()
        if width == 1440:
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opt = {"id":"opt-SJ0029", "name":"Optativa", "hours":64, "semester":10}
            for selected, ext, total in [([],142,4262),([opt],141,4325),([opt],142,4326)]:
                page.evaluate("""x=>localStorage.setItem("ufcPlanner:odontologia:2024.1:PlanV1",JSON.stringify(x))""",
                    {"done":reqs+[x["id"] for x in selected],"optatives":selected,"hours":{"ODON0002":88,"EXT0037":ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title",f"{total} de 4326 h curriculares")
                if total<4326: expect(page.locator("#percent")).not_to_have_text("100%")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE+"/?curso=farmacia")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/odontologia-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Odontologia: correquisitos, CRUTAC, TCC, extensão e progresso em {width}px")
    browser.close()
