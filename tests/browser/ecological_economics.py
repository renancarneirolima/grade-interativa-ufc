import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 850})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE + "/")
        page.get_by_role("searchbox", name="Nome do curso").fill("economia ecologica")
        link = page.get_by_role("link", name="Economia Ecológica", exact=True)
        assert "economia-ecologica.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Economia Ecológica")
        assert "economia-ecologica.svg" in banner.evaluate("el=>getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(30)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/192 h", "0/160 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("AK0047").click()
        expect(card("AK0046")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator("#detail")).to_contain_text("Trabalho de Campo Integrado I (pendente)")
        expect(page.locator("#detail")).not_to_contain_text("AK0032")
        expect(page.locator(".hours-breakdown dd")).to_have_text(["16 h", "32 h"])
        page.locator("#close").click()
        card("CCA0228").click()
        expect(card("AK0039")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text("80 h")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(10)
        expect(page.locator("#free-optative")).to_contain_text("0 / 512 h")
        page.locator(".optative-choice").filter(has_text="Educação Ambiental").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text("32 h")
        page.locator("#close").click()
        if width == 1440:
            required = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id":"opt-"+i,"name":i,"hours":64,"semester":8} for i in ("AB0092","AI0088","AI0206","AI0228","AI0236")]
            opts += [{"id":f"free-{i}","name":f"Optativa Livre {i}","hours":64,"semester":8,"free":True} for i in range(8)]
            def seed(ext):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:economia-ecologica:2026.1:PlanV1",JSON.stringify(x))""",
                    {"done":required+[x["id"] for x in opts],"optatives":opts,"hours":{"CCA0011":192,"EXT0102":ext}})
                page.reload()
            seed(159)
            expect(page.locator("#percent")).to_have_attribute("title", "3199 de 3200 h curriculares")
            seed(160)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3200 h")
            page.goto(BASE + "/?curso=agronomia")
            expect(page.locator("#hours")).to_have_text("0 h")
            page.goto(BASE + "/?curso=economia-ecologica")
            expect(page.locator("#percent")).to_have_text("100%")
        banner.screenshot(path=f"/tmp/ecological-economics-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Economia Ecológica: trabalhos de campo, TCC e extensão em {width}px")
    browser.close()
