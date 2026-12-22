import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 850})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(BASE + "/")
        page.get_by_role("searchbox", name="Nome do curso").fill("metalurgica")
        page.get_by_role("link", name="Engenharia Metalúrgica", exact=True).click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner).to_have_attribute("data-theme", "metalurgica")
        expect(banner.locator("h1")).to_have_text("Engenharia Metalúrgica")
        assert "metalurgica.svg" in banner.evaluate("el => getComputedStyle(el).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/120 h", "0/216 h"])
        expect(page.locator("#track-status")).to_contain_text("Falta concluir uma ênfase")
        card = lambda id: page.locator(f'[data-course-id="{id}"]')
        close = lambda: page.locator("#close").click()
        card("TJ0043").click()
        expect(page.locator("#detail")).to_contain_text("Para antecipar")
        expect(page.locator("#detail")).to_contain_text("1.800 h")
        expect(card("TJ0043")).to_have_class(re.compile(r"\bavailable\b"))
        close()
        card("TJ0105").click()
        expect(card("TJ0104")).to_have_class(re.compile("pending-prereq"))
        close()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(41)
        page.locator(".elective-tracks summary").click()
        expect(page.locator(".elective-tracks")).to_contain_text("0 / 224 h")
        page.locator("#optative-search").fill("gestao e empreendedorismo")
        expect(page.locator(".optative-choice:visible")).to_have_count(4)
        page.locator(".optative-choice").filter(has_text="Engenharia do Produto").click()
        expect(page.locator("#detail")).to_contain_text("Gestão de Projetos (pendente)")
        expect(page.locator("#detail")).to_contain_text("Ênfase: Gestão e Empreendedorismo")
        close()
        if width == 1440:
            ids = ["TK0235","TK0261","TK0262","TK0291"]
            items = [{"id": "opt-"+k, "name": k, "hours": 32 if k == "TK0291" else 64, "semester": 9} for k in ids]
            def load(done):
                page.evaluate("""plan=>localStorage.setItem(
                    "ufcPlanner:metalurgica:2023.1:PlanV1",JSON.stringify(plan))""",
                    {"done": done, "optatives": items})
                page.reload()
            load(["TK0294"] + ["opt-"+k for k in ids])
            expect(page.locator("#track-status")).to_contain_text("Falta concluir")
            page.locator("#optatives").click()
            page.locator(".elective-tracks summary").click()
            expect(page.locator(".elective-tracks")).to_contain_text("192 / 224 h")
            close()
            load(["TK0294","TD0982"] + ["opt-"+k for k in ids])
            expect(page.locator("#track-status")).to_have_text("Ênfase concluída: Gestão e Empreendedorismo.")
            expect(page.locator("#hours")).to_have_text("288 h")
            expect(page.locator("#percent")).to_have_attribute("title", "288 de 3600 h curriculares")
            page.locator("#optatives").click()
            page.locator(".elective-tracks summary").click()
            expect(page.locator(".elective-tracks")).to_contain_text("224 / 224 h")
            close()
        banner.screenshot(path=f"/tmp/metalurgica-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Metalúrgica: banner, catálogo, estágio, PFC e ênfase em {width}px")
    browser.close()
