import re

from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda err: errors.append(str(err)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("smd noturno")
        link = page.get_by_role("link", name="Sistemas e Mídias Digitais (Noturno)", exact=True)
        expect(link).to_be_visible()
        assert "smd-noturno.svg" in link.evaluate("el => getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text(re.compile("Sistemas e Mídias Digitais"))
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(9)
        expect(page.locator(".term [data-course-id]")).to_have_count(22)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/128 h", "0/64 h"])
        card = lambda id: page.locator(f'[data-course-id="{id}"]')
        card("SMD0140").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["32 h", "32 h"])
        expect(card("SMD0136")).to_have_class(re.compile("pending-prereq"))
        expect(card("SMD0137")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        expect(card("SMD0111").locator("xpath=ancestor::*[contains(@class, 'term')][1]")).to_contain_text("8º semestre")
        expect(card("SMD0077").locator("xpath=ancestor::*[contains(@class, 'term')][1]")).to_contain_text("9º semestre")
        card("SMD0077").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["64 h", "64 h"])
        expect(card("SMD0111")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(62)
        expect(page.locator(".elective-groups dd")).to_have_text(["0 / 576 h", "0 / 256 h", "0 / 192 h", "0 / 192 h"])
        expect(page.locator("#free-optative")).to_contain_text("0 / 256 h")
        page.get_by_role("button", name=re.compile("Sistemas Distribuídos")).click()
        expect(page.locator("#detail")).to_contain_text("Programação Orientada a Objetos")
        expect(page.locator("#detail")).to_contain_text("Redes de Computadores")
        page.locator("#close").click()
        page.locator("#optatives").click()
        page.locator(".optative-choice").filter(has_text="Tecnodocência EaD").click()
        expect(page.locator(".hours-breakdown dt")).to_have_text(["EaD"])
        expect(page.locator(".hours-breakdown dd")).to_have_text(["64 h"])
        page.locator("#close").click()
        if width == 1440:
            mandatory = page.locator(".term [data-course-id]").evaluate_all("nodes => nodes.map(c => c.dataset.courseId)")
            g4 = ["SMD0030","SMD0098","SMD0033","SMD0144","SMD0037"]
            g5 = ["SMD0099","SMD0110","SMD0143"]
            ext = ["SMD0145","SMD0083","SMD0146"]
            ordinary = ["AI0193","CJ0101","HLL0077","SMD0039"]
            for ids, balance, ucee, total in [(g4+g5[:2]+ext+ordinary,256,64,2816),
                                             (g4+g5+ext[:2]+ordinary,256,64,2816),
                                             (g4+g5+ext+ordinary,256,63,2879),
                                             (g4+g5+ext+ordinary,256,64,2880)]:
                done = [{"id":"opt-"+id,"name":id,"hours":64,"semester":9} for id in ids]
                done.append({"id":"free-1","name":"Optativas livres","hours":balance,"semester":9,"free":True})
                page.evaluate("""x=>localStorage.setItem("ufcPlanner:smd-noturno:2025.1:PlanV1",JSON.stringify(x))""",
                              {"done":mandatory+[r["id"] for r in done],"optatives":done,"hours":{"SMDG0002":128,"EXT0076":ucee}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{total} de 2880 h curriculares")
                if total != 2880:
                    expect(page.locator("#percent")).not_to_have_text("100%")
            expect(page.locator("#percent")).to_have_text("100%")
            page.locator("#optatives").click()
            expect(page.locator(".elective-groups dd")).to_have_text(["576 / 576 h","256 / 256 h","192 / 192 h","192 / 192 h"])
            page.goto(BASE + "/?curso=smd")
            expect(page.locator("#hours")).to_have_text("0 h")
            expect(page.locator(".term")).to_have_count(8)
            page.goto(BASE + "/?curso=smd-noturno")
            expect(page.locator("#percent")).to_have_text("100%")
        else:
            banner.screenshot(path=f"/tmp/smd-noturno-{width}.png")
        assert not errors, errors
        page.close()
        print(f"SMD Noturno: eletivas, extensão e TCC em {width}px")
    browser.close()
