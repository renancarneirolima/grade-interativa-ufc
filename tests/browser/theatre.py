import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

slug = "teatro"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(BASE)
        page.get_by_role("searchbox", name="Nome do curso").fill("teatro")
        link = page.get_by_role("link", name="Teatro (Licenciatura)", exact=True)
        assert slug + ".svg" in link.evaluate("el=>getComputedStyle(el).backgroundImage")
        if width == 390:
            link.screenshot(path="/tmp/teatro-home.png")
        link.click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner.locator("h1")).to_have_text("Teatro (Licenciatura)")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".term")).to_have_count(8)
        expect(page.locator(".term [data-course-id]")).to_have_count(43)
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/200 h", "0/219 h"])
        expect(page.locator("#track-status")).to_contain_text("Autorias Coletivas da Cena: 0/240 h")
        card = lambda key: page.locator(f'[data-course-id="{key}"]')
        card("ICA3313").click()
        expect(card("ICA3311")).to_have_class(re.compile("pending-prereq"))
        expect(card("ICA3310")).not_to_have_class(re.compile("pending-prereq"))
        expect(page.locator(".hours-breakdown dd")).to_have_text(["16 h", "144 h", "32 h"])
        page.locator("#close").click()
        card("ICA3307").click()
        expect(card("ICA3301")).to_have_class(re.compile("pending-prereq"))
        expect(page.locator("#panel")).to_contain_text("O PPC pede os Estágios I, II e III")
        expect(page.locator(".hours-breakdown dd")).to_have_text(["48 h", "64 h"])
        page.locator("#close").click()
        card("EXT0008").click()
        expect(page.locator("#panel")).to_contain_text("Registre 219 h de ações validadas")
        page.locator("#close").click()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(94)
        expect(page.locator("#free-optative")).to_contain_text("0 / 128 h")
        expect(page.locator("#panel")).to_contain_text("256 h de optativas além das 240 h")
        page.locator("#close").click()
        if width == 1440:
            paths = ["ICA3308","ICA3309","ICA3310","ICA3312","ICA3311","ICA3313"]
            reqs = page.locator(".term [data-course-id]").evaluate_all("nodes=>nodes.map(c=>c.dataset.courseId)")
            common = [x for x in reqs if x not in paths]
            opts = [{"id":"opt-"+k, "name":"Optativa", "hours":64, "semester":8} for k in ("ICA0415","ICA0486")]
            opts.append({"id":"free-theatre-complete", "name":"Horas livres", "hours":128, "semester":8, "free":True})
            for done, ext, sum_hours in ((paths[:2],219,3363),([paths[0],paths[3]],219,3171),(paths,218,3362),(paths,219,3363)):
                page.evaluate("""x=>localStorage.setItem(
                    "ufcPlanner:teatro:2020.1:PlanV1",JSON.stringify(x))""",
                    {"done":common+done+[x["id"] for x in opts],"optatives":opts,"hours":{"TEA0001":200,"EXT0008":ext}})
                page.reload()
                expect(page.locator("#percent")).to_have_attribute("title", f"{sum_hours} de 3363 h curriculares")
                if sum_hours < 3363:
                    expect(page.locator("#percent")).not_to_have_text("100%")
            expect(page.locator("#percent")).to_have_text("100%")
            page.goto(BASE + "/?curso=publicidade-propaganda")
            expect(page.locator("#hours")).to_have_text("0 h")
        else:
            banner.screenshot(path=f"/tmp/teatro-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Teatro: identidade, ênfases, estágios e horas em {width}px")
    browser.close()
