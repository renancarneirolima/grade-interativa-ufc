import json
import re
from pathlib import Path
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

s = (Path(__file__).resolve().parents[2] / "js/telecom.js").read_text()
rows = [json.loads(line.strip().rstrip(",")) for line in s.split("const telecomElectives")[0].splitlines() if line.startswith("  [")]
through_ninth = [r[0] for r in rows if isinstance(r[2], int) and r[2] < 10]
assert sum(sum(r[3]) for r in rows if r[0] in through_ninth) == 2192
plan_key = "ufcPlanner:telecom:2024.1:PlanV1"
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 850})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(BASE + "/")
        page.get_by_role("searchbox", name="Nome do curso").fill("telecomunicacoes")
        page.get_by_role("link", name="Engenharia de Telecomunicações", exact=True).click()
        page.get_by_role("button", name="Não", exact=True).click()
        banner = page.locator("#planner-banner")
        expect(banner).to_have_attribute("data-theme", "telecom")
        expect(banner.locator("h1")).to_have_text("Engenharia de Telecomunicações")
        assert "telecom.svg" in banner.evaluate("e=>getComputedStyle(e).backgroundImage")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        title = banner.locator("h1")
        assert title.evaluate("""el => [...el.childNodes].filter(n=>n.nodeType===3).every(n=>{
          const r=document.createRange(); r.selectNode(n); return r.getClientRects().length===1;
        })""")
        card = lambda id: page.locator(f'[data-course-id="{id}"]')
        close = lambda: page.locator("#close").click()
        expect(page.locator(".parallel-cards .tag")).to_have_text(["0/48 h", "0/368 h"])
        card("TI0195").click()
        expect(page.locator("#detail")).to_contain_text("Correquisitos")
        expect(page.locator("#detail")).to_contain_text("Circuitos Digitais")
        close()
        card("TI0203").click()
        expect(card("TI0199")).to_have_class(re.compile("pending-prereq"))
        close()
        page.locator("#optatives").click()
        expect(page.locator(".optative-choice")).to_have_count(40)
        page.get_by_role("button", name="Computação Quântica I 64 h", exact=True).click()
        expect(page.locator("#detail")).to_contain_text("48 h")
        expect(page.locator("#detail")).to_contain_text("16 h")
        close()
        if width == 1440:
            def load(done, ac, extension, electives=()):
                items = [{"id": "opt-"+c, "name": c, "hours": 64, "semester": 9} for c in electives]
                plan = {"done": done, "hours": {"ECT0003": ac, "EXT0043": extension}, "optatives": items}
                page.evaluate("([key, data])=>localStorage.setItem(key, JSON.stringify(data))", [plan_key, plan])
                page.reload()
            load(through_ninth, 48, 279)
            expect(card("TI0134")).to_have_class(re.compile(r"\blocked\b"))
            card("TI0134").click()
            expect(page.locator("#detail")).to_contain_text("2.519 / 2.520 h")
            close()
            load(through_ninth, 48, 280)
            expect(card("TI0134")).to_have_class(re.compile(r"\bavailable\b"))
            opts = ["TI0192", "HLL0077", "TI0228", "TI0129", "TI0130", "TI0121"]
            done = through_ninth + ["opt-"+c for c in opts]
            load(done, 48, 367, opts)
            card("TI0212").click()
            expect(page.locator("#detail")).to_contain_text("2.959 / 2.960 h")
            close()
            load(done, 48, 368, opts)
            expect(card("TI0212")).to_have_class(re.compile(r"\bavailable\b"))
            load(done+["TI0134"], 47, 368, opts)
            expect(card("TI0212")).to_have_class(re.compile(r"\blocked\b"))
            card("TI0212").click()
            expect(page.locator("#detail")).to_contain_text("Atividades Complementares (pendente)")
            close()
            opts = ["TI0129", "TI0130", "TI0121", "TI0230"]
            load(through_ninth+["opt-TI0129"], 0, 0, opts)
            expect(card("opt-TI0230")).to_have_class(re.compile(r"\blocked\b"))
            for choice in ("TI0130", "TI0121"):
                load(through_ninth+["opt-TI0129", "opt-"+choice], 0, 0, opts)
                expect(card("opt-TI0230")).to_have_class(re.compile(r"\bavailable\b"))
        banner.screenshot(path=f"/tmp/telecom-{width}.png")
        assert not errors, errors
        page.close()
        print(f"Telecomunicações: navegação, regras, horas e banner a {width} px")
    browser.close()
