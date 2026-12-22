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
        page.get_by_role("searchbox", name="Nome do curso").fill("historia")
        link = page.get_by_role("link", name="História", exact=True)
        assert "historia.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("História")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(39)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/144 h", "0/64 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("HI0104").click()
        expect(card("HI0056")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text(["16 h","48 h"])
        page.locator("#close").click()
        for key, h in [("HI0169","50 h"),("HI0173","100 h"),("HI0174","48 h"),("HI0175","48 h")]:
            card(key).click()
            expect(page.locator(".hours-breakdown dd")).to_have_text(h)
            expect(page.locator("#toggle")).not_to_have_class(re.compile("locked-action"))
            page.locator("#close").click()
        card("HI0145").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["16 h","16 h","64 h"])
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(24)
        expect(page.locator("#free-optative")).to_contain_text("0 / 128 h")
        page.locator(".optative-choice").filter(has_text="Campo").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["8 h","24 h"])
        expect(page.locator("#detail")).to_contain_text("equivalente a História do Brasil Colônia")
        page.locator("#close").click()
        if width == 1440:
            required = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id":"opt-"+i,"name":i,"hours":64,"semester":7} for i in ["HD0789","HD0957","HD0982","HI0021","HI0054"]]
            def seed(extension):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:historia:2026.1:PlanV1",JSON.stringify(x))""",
                    {"done":required+[x["id"] for x in opts],"optatives":opts,"hours":{"HI0176":144,"EXT0028":extension}})
                page.reload()
            seed(63)
            expect(page.locator("#percent")).to_have_attribute("title", "3199 de 3200 h curriculares")
            seed(64)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3200 h")
            page.goto(BASE + "/?curso=sociais-licenciatura")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/history-{width}.png")
        assert not errors, errors
        page.close()
        print(f"História: cinco estágios, dois TCCs, extensão e optativas em {width}px")
    browser.close()
