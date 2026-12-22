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
        page.get_by_role("searchbox", name="Nome do curso").fill("zootecnia")
        link = page.get_by_role("link", name="Zootecnia", exact=True)
        assert "zootecnia.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Zootecnia")
        assert "zootecnia.svg" in banner.evaluate("el=>getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(10)
        expect(page.locator(".term [data-course-id]")).to_have_count(47)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/90 h", "0/362 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("AB0065").click()
        expect(card("AB0966")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator("#detail")).to_contain_text("Fundamentos de Economia Rural I (pendente)")
        expect(page.locator("#detail")).not_to_contain_text("AB0062")
        page.locator("#close").click()
        for offset, term in enumerate(range(7, 11), 3):
            stage = page.locator(".term").nth(term - 1).locator(f'[data-course-id="ZOO000{offset}"]')
            stage.click()
            expect(page.locator(".hours-breakdown dt")).to_have_text("Estágio (prática)")
            expect(page.locator(".hours-breakdown dd")).to_have_text("60 h")
            expect(stage).not_to_have_class(re.compile("locked"))
            page.locator("#close").click()
        card("ZOO0007").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text("32 h")
        expect(page.locator("#detail")).to_contain_text("matrícula é feita pela coordenação")
        page.locator("#close").click()
        card("EXT0077").click()
        expect(page.locator("#detail")).to_contain_text("80%")
        expect(page.locator("#detail")).to_contain_text("20%")
        page.locator("#hours-input").fill("16")
        page.locator("#save-hours").click()
        page.locator("#close").click()
        expect(card("EXT0077").locator(".tag")).to_have_text("16/362 h")
        expect(card("ZOO0002").locator(".tag")).to_have_text("0/90 h")
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(49)
        expect(page.locator("#free-optative")).to_contain_text("0 / 160 h")
        page.locator(".optative-choice").filter(has_text="Aves Alternativas").click()
        expect(page.locator("#detail")).to_contain_text("Avicultura")
        expect(page.locator("#detail")).not_to_contain_text("AF0744")
        page.locator("#close").click()
        page.locator("#optatives").click()
        page.locator(".optative-choice").filter(has_text="Toxicologia Aplicada à Produção Animal").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["32 h", "16 h"])
        page.locator("#close").click()
        if width == 1440:
            required = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id":"opt-"+i,"name":i,"hours":64,"semester":10} for i in
                    ("AF0741","AF0742","AF0726","AF0707","AB0004","AI0261")]
            opts.append({"id":"free-0","name":"Optativa Livre","hours":28,"semester":10,"free":True})
            def seed(ext):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:zootecnia:2025.1:PlanV1",JSON.stringify(x))""",
                    {"done":required+[x["id"] for x in opts],"optatives":opts,"hours":{"ZOO0002":90,"EXT0077":ext}})
                page.reload()
            seed(361)
            expect(page.locator("#percent")).to_have_attribute("title", "3615 de 3616 h curriculares")
            seed(362)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3616 h")
            page.goto(BASE + "/?curso=pesca")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/zootecnia-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Zootecnia: quatro estágios, extensão e catálogo conferidos em {width}px")
    browser.close()
