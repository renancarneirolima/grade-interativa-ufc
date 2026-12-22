import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE + "/")
        page.get_by_role("searchbox", name="Nome do curso").fill("letras espanhol")
        link = page.get_by_role("link", name="Letras – Espanhol", exact=True)
        assert "letras-espanhol.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Letras – Espanhol")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(37)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/200 h", "0/324 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        for ident, required_id, hours in [("HC0952","HC0941","80 h"),("HC0949","HC0935","96 h"),("HC0898","HC0935","32 h")]:
            card(ident).click()
            expect(card(required_id)).to_have_class(re.compile("pending-prereq"))
            expect(page.locator(".hours-breakdown dd")).to_have_text(hours)
            page.locator("#close").click()
        card("HC0919").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["32 h","32 h"])
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(36)
        expect(page.locator("#free-optative")).to_contain_text("0 / 320 h")
        page.locator(".optative-choice").filter(has_text="Práticas Orais").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["28 h","36 h"])
        expect(page.locator("#detail")).to_contain_text("Espanhol V")
        page.locator("#close").click()
        if width == 1440:
            req = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id":"opt-"+i,"name":i,"hours":64,"semester":7} for i in ["HC0825","HC0917","HC0918","HC0926","HC0930"]]
            for ext in (323,324):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:letras-espanhol:2020.1:PlanV1",JSON.stringify(x))""",
                    {"done":req+[x["id"] for x in opts],"optatives":opts,"hours":{"LESP0001":200,"EXT0006":ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{2904+ext} de 3228 h curriculares")
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3228 h")
            page.goto(BASE + "/?curso=letras-portugues")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/espanhol-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Letras – Espanhol: estágios, TCC, optativas e extensão em {width}px")
    browser.close()
