import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "filosofia-licenciatura"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("filosofia")
        results = page.locator("#explore-cards .course-choice:visible")
        expect(results).to_have_count(2)
        expect(page.get_by_role("link", name="Filosofia (Bacharelado)", exact=True)).to_be_visible()
        link = page.get_by_role("link", name="Filosofia (Licenciatura)", exact=True)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Filosofia (Licenciatura)")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(9)
        expect(page.locator(".term [data-course-id]")).to_have_count(36)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/80 h", "0/64 h"])
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("FC0921").click()
        expect(card("FC0918")).to_have_class(re.compile("pending-prereq"))
        page.locator("#close").click()
        card("FC0912").click()
        expect(page.locator(".hours-breakdown dd")).to_have_text(["20 h", "60 h"])
        expect(page.locator("#panel")).to_contain_text("outras 400 h")
        page.locator("#close").click()
        card("FC0981").click()
        expect(page.locator(".hours-breakdown dt").last).to_have_text("Prática de Ensino")
        expect(page.locator(".hours-breakdown dd")).to_have_text(["20 h", "100 h"])
        page.locator("#close").click()
        card("EXT0035").click()
        expect(page.locator("#panel")).to_contain_text("256 h de extensão")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(93)
        expect(page.locator("#free-optative")).to_contain_text("0 / 320 h")
        page.locator("#close").click()
        if width == 1440:
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            opts = [{"id":"free-philosophy-lic", "name":"Horas livres", "hours":320, "semester":8, "free":True}]
            opts += [{"id":"opt-"+k,"name":"Optativa","hours":64,"semester":8} for k in ("FC0011","FC0014")]
            for selected, ext, sum_hours in ((opts[:2],64,3184),(opts,63,3199),(opts,64,3200)):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:filosofia-licenciatura:2024.1:PlanV1",JSON.stringify(x))""",
                    {"done":reqs+[x["id"] for x in selected], "optatives":selected, "hours":{"FILS0003":80, "EXT0035":ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{sum_hours} de 3200 h curriculares")
                if sum_hours<3200:
                    expect(page.locator("#percent")).not_to_have_text("100%")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=filosofia-bacharelado")
            expect(page.locator("#hours")).to_have_text("0 h")
            expect(page.locator(".term")).to_have_count(8)
        else:
            banner.screenshot(path=f"/tmp/filosofia-lic-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Filosofia licenciatura: identidade, estágios, práticas e progresso em {width}px")
    browser.close()
