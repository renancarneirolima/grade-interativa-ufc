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
        page.get_by_role("searchbox", name="Nome do curso").fill("danca licenciatura")
        link = page.get_by_role("link", name="Dança (Licenciatura)", exact=True)
        expect(link).to_be_visible()
        assert "danca-licenciatura.svg" in link.evaluate("el => getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Dança (Licenciatura)")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(33)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/112 h", "0/224 h"])
        card = lambda id: page.locator(f'[data-course-id="{id}"]')
        card("ICA3586").click()
        expect(page.locator("#detail")).to_contain_text("oito etapas de 50 h")
        expect(page.locator(".hours-breakdown dd")).to_have_text(["50 h"])
        page.locator("#close").click()
        card("ICA3593").click()
        expect(card("ICA3591")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("ICA1297").click()
        expect(card("ICA3418")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("EXT0059").click()
        expect(page.locator("#detail")).to_contain_text("96 h nas disciplinas")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(97)
        expect(page.locator("#free-optative")).to_have_count(0)
        expect(page.locator("#detail")).to_contain_text("704 h de optativas")
        page.locator("#close").click()
        if width == 1440:
            mandatory = page.locator(".term [data-course-id]").evaluate_all("nodes => nodes.map(c => c.dataset.courseId)")
            opts = [{"id":"opt-"+id,"name":id,"hours":64,"semester":8} for id in [
                "ICA0200","ICA0201","ICA0486","ICA0490","ICA0491","ICA0496","ICA0498","ICA0567","ICA0570","ICA1261","ICA1262"]]
            for ucee, total in [(223,3199),(224,3200)]:
                page.evaluate("""x=>localStorage.setItem("ufcPlanner:danca-licenciatura:2026.2:PlanV1",JSON.stringify(x))""",
                              {"done":mandatory+[r["id"] for r in opts],"optatives":opts,"hours":{"DAN0003":112,"EXT0059":ucee}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{total} de 3200 h curriculares")
                if ucee==223:
                    expect(page.locator("#percent")).not_to_have_text("100%")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=danca-bacharelado")
            expect(page.locator("#hours")).to_have_text("0 h")
            expect(page.locator(".parallel-cards .tag")).to_have_text(["0/96 h", "0/192 h"])
        else:
            banner.screenshot(path=f"/tmp/danca-licenciatura-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Dança Licenciatura: estágios, extensão e optativas em {width}px")
    browser.close()
