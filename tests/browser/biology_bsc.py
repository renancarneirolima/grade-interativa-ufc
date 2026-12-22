import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width":width, "height":850})
        errors = []
        page.on("pageerror", lambda err: errors.append(str(err)))
        page.goto(BASE + "/")
        page.get_by_role("searchbox", name="Nome do curso").fill("ciencias biologicas bacharelado")
        link = page.get_by_role("link", name="Ciências Biológicas (Bacharelado)", exact=True)
        assert "ciencias-biologicas-bacharelado.svg" in link.evaluate("el => getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Ciências Biológicas (Bacharelado)")
        assert "ciencias-biologicas-bacharelado.svg" in banner.evaluate("el => getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/190 h", "0/186 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("CH0012").click()
        expect(page.locator("#detail")).to_contain_text("Morfologia e Taxonomia de Espermatófitas")
        expect(card("CH0875")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("CH0017").click()
        expect(page.locator("#detail")).to_contain_text("Planeje o Estágio II depois do I")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(53)
        expect(page.locator("#free-optative")).to_contain_text("0 / 256 h")
        page.locator(".optative-choice").filter(has_text="Biologia de Campo").filter(has_not_text="Aplicada").click()
        expect(page.locator("#detail")).to_contain_text("Fundamentos de Estatística")
        page.locator("#close").click()
        if width == 1440:
            regular = page.locator(".term [data-course-id]").evaluate_all("cards => cards.map(c=>c.dataset.courseId)")
            assert len(regular) == 29
            listed = ["AE0379", "CH0813", "CH0801", "AB0093", "AD0215", "CF0677"]
            choices = [{"id":"opt-"+k,"name":k,"hours":64,"semester":7} for k in listed]
            free = lambda hours: {"id":"free-test","name":"Livre","hours":hours,"semester":8,"free":True}
            def seed(ext, free_hours):
                opts=choices+[free(free_hours)]
                page.evaluate("""plan=>localStorage.setItem(
                    "ufcPlanner:ciencias-biologicas-bacharelado:2026.2:PlanV1",JSON.stringify(plan))""",
                    {"done":regular+[c["id"] for c in opts], "optatives":opts, "hours":{"BIO0002":190,"EXT0104":ext}})
                page.reload()
            seed(52,256)
            expect(page.locator("#percent")).to_have_attribute("title","3066 de 3200 h curriculares")
            seed(186,240)
            expect(page.locator("#percent")).to_have_attribute("title","3184 de 3200 h curriculares")
            seed(186,256)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3200 h")
        banner.screenshot(path=f"/tmp/biology-bsc-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Biológicas bacharelado: banner, requisitos e contagem curricular em {width}px")
    browser.close()
