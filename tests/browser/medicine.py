import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width":width,"height":900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox",name="Nome do curso").fill("medicina")
        link = page.get_by_role("link",name="Medicina",exact=True)
        expect(page.locator("#explore-cards .course-choice:visible")).to_have_count(1)
        assert "medicina.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        expect(page.locator("#planner-banner h1")).to_have_text("Medicina")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(12)
        expect(page.locator(".term [data-course-id]")).to_have_count(56)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/110 h", "0/30 h"])
        card = lambda id: page.locator(f'[data-course-id="{id}"]')
        card("SC0003").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["36 h","44 h","16 h"])
        page.locator("#close").click()
        card("SD0002").click()
        expect(card("SC0003")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        open_catalog = lambda: page.get_by_role("button",name="Optativas e Internato").click()
        pick = lambda name: page.locator(".optative-choice").filter(has_text=name).click()
        open_catalog()
        expect(page.locator(".optative-choice")).to_have_count(75)
        expect(page.locator("#free-optative")).to_contain_text("0 / 60 h")
        expect(page.locator(".elective-groups")).to_contain_text("0 / 3680 h")
        pick(re.compile(r"Internato em Saúde Mental \(com recesso\)", re.I))
        expect(page.locator("#detail")).to_contain_text("240 h optativas")
        expect(page.locator("#optative-semester option")).to_have_count(4)
        expect(page.locator("#optative-semester")).to_have_value("9")
        page.locator("#confirm-optative").click()
        open_catalog()
        pick(re.compile(r"Internato em Saúde Mental\s*Internato · 360 h"))
        expect(page.locator("#confirm-optative")).to_be_disabled()
        expect(page.locator("#detail")).to_contain_text("Já há uma opção desta área")
        page.locator("#close").click()
        if width == 1440:
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId).filter(id=>!id.startsWith('opt-'))")
            chosen = [
                ("SB0014",680),("SB0017",200),("SD0010",560),("SD0013",200),
                ("SE0010",680),("SS0026",680),("SS0028",680),
                ("SB0500",40),("SG0394",40),("SG0393",40),("SC0158",20)]
            good = [{"id":"opt-"+i,"name":"Componente","hours":h,"semester":9 if n<7 else 8} for n,(i,h) in enumerate(chosen)]
            good += [{"id":"free-medicina","name":"Horas livres","hours":60,"semester":8,"free":True}]
            corrupt = [{"id":"opt-"+i,"name":"Componente","hours":h,"semester":9} for i,h in [("SB0016",360),("SD0011",360)]]
            for items, ext, done, total in [
                (good[:-1],30,reqs,8236),(good,29,reqs,8295),
                (good+corrupt,30,reqs,8296),(good,30,reqs,8296),
                (good[:6]+corrupt+good[7:],30,reqs,7616),
            ]:
                page.evaluate("""x=>localStorage.setItem("ufcPlanner:medicina:2024.2:PlanV1",JSON.stringify(x))""",
                    {"done":done+[x["id"] for x in items], "optatives":items, "hours":{"MED0002":110,"EXT0058":ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title",f"{total} de 8296 h curriculares")
                if total<8296: expect(page.locator("#percent")).not_to_have_text("100%")
                else: expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE+"/?curso=secretariado-executivo")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            page.locator("#planner-banner").screenshot(path=f"/tmp/medicina-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Medicina: rodízios, férias, horas e extensão em {width}px")
    browser.close()
