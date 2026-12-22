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
        page.get_by_role("searchbox", name="Nome do curso").fill("ciencias sociais")
        link = page.get_by_role("link", name="Ciências Sociais (Bacharelado)", exact=True)
        assert "sociais-bacharelado.svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Ciências Sociais (Bacharelado)")
        expect(banner.locator("h1 br")).to_have_count(1)
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(25)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/88 h", "0/264 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("HD1067").click()
        expect(card("HD1066")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text("128 h")
        page.locator("#close").click()
        card("HD1020").click()
        expect(card("HD1067")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text("160 h")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(82)
        expect(page.locator("#free-optative")).to_contain_text("0 / 192 h")
        expect(page.locator(".elective-groups")).to_contain_text("0 / 256 h")
        expect(page.locator(".elective-groups")).to_contain_text("0 / 128 h")
        page.locator(".optative-choice").filter(has_text="Estágio Profissional Supervisionado").click()
        expect(page.locator("#detail")).to_contain_text("Estágio optativo de 120 h")
        page.locator("#close").click()
        if width == 1440:
            required = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            units = ["antropologia-e-educacao","antropologia-da-economia","sociedades-camponesas",
                     "antropologia-e-familia","antropologia-e-midias","antropologia-da-politica"]
            special = ["pluralidade-metodologica-da-pesquisa-nas-ciencias-sociais","projetos-sociais-e-politicas-publicas",
                       "estado-etica-e-direitos-humanos","juventudes-nas-sociedades-contemporaneas",
                       "marcadores-sociais-da-diferenca","saberes-e-culturas-afro-brasileiras"]
            def seed(ids, ext):
                opts = [{"id":"opt-"+i,"name":i,"hours":64,"semester":8} for i in ids]
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:sociais-bacharelado:2024.1:PlanV1",JSON.stringify(x))""",
                    {"done":required+[x["id"] for x in opts],"optatives":opts,"hours":{"CSS0002":88,"EXT0038":ext}})
                page.reload()
            seed(units[:3]+special,264)
            expect(page.locator("#percent")).to_have_attribute("title", "2576 de 2640 h curriculares")
            seed(units+special[:3],263)
            expect(page.locator("#percent")).to_have_attribute("title", "2639 de 2640 h curriculares")
            seed(units+special[:3],264)
            expect(page.locator("#percent")).to_have_text("100%")
            expect(page.locator("#hours")).to_have_text("2640 h")
            page.goto(BASE + "/?curso=biblioteconomia")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/sociais-bsc-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Ciências Sociais Bacharelado: grupos, pesquisa, extensão e isolamento em {width}px")
    browser.close()
