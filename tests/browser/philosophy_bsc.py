import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "filosofia-bacharelado"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("filosofia")
        link = page.get_by_role("link", name="Filosofia (Bacharelado)", exact=True)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Filosofia (Bacharelado)")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(23)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/112 h", "0/64 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("FC0874").click()
        expect(card("FC0872")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text(["16 h", "48 h"])
        page.locator("#close").click()
        card("FC0870").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["16 h", "64 h"])
        page.locator("#close").click()
        card("EXT0035").click()
        expect(page.locator("#panel")).to_contain_text("já incluem 256 h de extensão")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(94)
        expect(page.locator("#free-optative")).to_contain_text("0 / 320 h")
        page.locator(".optative-choice").get_by_text("Filosofia da Tecnologia", exact=True).click()
        expect(page.locator("#panel")).to_contain_text("Introdução à Filosofia")
        page.locator("#close").click()
        if width == 1440:
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id":"opt-"+k, "name":"Optativa", "hours":64, "semester":8} for k in ("FC0011","FC0014","ICA0875","ICA0876","ICA0877","ICA0878","ICA0879","ICA0880","ICA0881","ICA0882","ICA0883","ICA0884")]
            opts.append({"id":"free-philosophy-complete", "name":"Horas livres", "hours":320, "semester":8, "free":True})
            for ext in (63,64):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:filosofia-bacharelado:2024.1:PlanV1",JSON.stringify(x))""",
                    {"done":reqs+[x["id"] for x in opts],"optatives":opts,"hours":{"FILS0002":112,"EXT0035":ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{2736+ext} de 2800 h curriculares")
                if ext == 63:
                    expect(page.locator("#percent")).not_to_have_text("100%")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=teatro")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/filosofia-bsc-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Filosofia bacharelado: identidade, monografia, extensão e horas em {width}px")
    browser.close()
