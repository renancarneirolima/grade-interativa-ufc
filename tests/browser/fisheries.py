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
        page.get_by_role("searchbox", name="Nome do curso").fill("pesca")
        link = page.get_by_role("link", name="Engenharia de Pesca", exact=True)
        assert "pesca.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Engenharia de Pesca")
        assert "pesca.svg" in banner.evaluate("el=>getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(10)
        expect(page.locator(".term [data-course-id]")).to_have_count(44)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/136 h", "0/360 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        for key, prereq, title in [
            ("AE0426","AE0397","Piscicultura Continental"),
            ("AE0427","AE0426","Estágio Supervisionado I"),
            ("AE0428","AE0425","Metodologia Científica"),
        ]:
            card(key).click()
            expect(card(prereq)).to_have_class(re.compile("pending-prereq"))
            expect(page.locator("#detail")).to_contain_text(title + " (pendente)")
            expect(page.locator("#detail")).not_to_contain_text(prereq)
            page.locator("#close").click()
        card("AE0370").click()
        expect(page.locator("#detail")).to_contain_text("Cálculo Fundamental I")
        expect(card("CB0441")).not_to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("AB0069").click()
        expect(page.locator(".hours-breakdown dt")).to_have_text("Aulas")
        page.locator("#toggle").click()
        page.locator("#close").click()
        expect(page.locator("#hours")).to_have_text("64 h")
        expect(card("EXT0098").locator(".tag")).to_have_text("0/360 h")
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(36)
        expect(page.locator("#free-optative")).to_contain_text("0 / 96 h")
        page.locator(".optative-choice").filter(has_text="Projetos para Engenharia de Pesca").click()
        expect(page.locator("#detail")).to_contain_text("Metodologia Científica")
        page.locator("#close").click()
        if width == 1440:
            required = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id":"opt-"+i,"name":i,"hours":h,"semester":10} for i,h in
                    [("IUV0005",64),("HLL0077",64),("PC0353",64),("AB0066",48)]]
            def seed(ext):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:pesca:2025.2:PlanV1",JSON.stringify(x))""",
                    {"done":required+[x["id"] for x in opts],"optatives":opts,"hours":{"EDP0002":136,"EXT0098":ext}})
                page.reload()
            seed(359)
            expect(page.locator("#percent")).to_have_attribute("title", "3599 de 3600 h curriculares")
            seed(360)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("3600 h")
            page.goto(BASE + "/?curso=alimentos")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/fisheries-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Engenharia de Pesca: pré-requisitos, optativas e extensão em {width}px")
    browser.close()
