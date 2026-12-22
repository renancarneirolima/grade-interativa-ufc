import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "publicidade-propaganda"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("publicidade")
        link = page.get_by_role("link", name="Publicidade e Propaganda", exact=True)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        if width == 390:
            link.screenshot(path="/tmp/publicidade-home.png")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Publicidade e Propaganda")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(29)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/64 h", "0/270 h"])
        expect(page.locator("#track-status")).to_contain_text("Produção Publicitária: 0/224 h")
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("ICA0198").click()
        expect(card("ICA0196")).to_have_class(re.compile("pending-prereq"))
        expect(card("ICA0195")).not_to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text(["160 h"])
        page.locator("#close").click()
        card("ICA0190").click()
        expect(card("ICA0189")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text(["48 h", "16 h"])
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(143)
        expect(page.locator("#free-optative")).to_contain_text("0 / 320 h")
        page.locator(".optative-choice").get_by_text("Estágio Supervisionado em Publicidade", exact=True).click()
        expect(page.locator("#panel")).to_contain_text("O estágio é optativo (96 h)")
        page.locator("#close").click()
        if width == 1440:
            paths = ["ICA0195", "ICA0197", "ICA0196", "ICA0198"]
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            common = [x for x in reqs if x not in paths]
            opts = [{"id":"opt-"+k, "name":"Optativa", "hours":h, "semester":8} for k,h in (
                ("ICA2114",96),("ICA1438",64),("ICA1439",64))]
            opts.append({"id":"free-advertising-complete", "name":"Horas livres", "hours":320, "semester":8, "free":True})
            for done, ext, sum_hours in ((paths[:2],270,2700),([paths[0],paths[3]],270,2540),(paths,269,2699),(paths,270,2700)):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:publicidade-propaganda:2024.2:PlanV1",JSON.stringify(x))""",
                    {"done":common+done+[x["id"] for x in opts],"optatives":opts,"hours":{"PUBL0002":64,"EXT0071":ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{sum_hours} de 2700 h curriculares")
                if sum_hours < 2700:
                    expect(page.locator("#percent")).not_to_have_text("100%")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=musica")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/publicidade-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Publicidade: identidade, trilhas de TCC e horas em {width}px")
    browser.close()
