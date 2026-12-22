from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

palettes = {
    "computacao": ("rgb(23, 70, 177)", "rgb(234, 241, 254)", "calc1"),
    "producao": ("rgb(23, 90, 179)", "rgb(230, 241, 252)", "CB0704"),
    "mecanica": ("rgb(66, 88, 106)", "rgb(233, 238, 241)", "calc1"),
    "eletrica": ("rgb(128, 80, 16)", "rgb(245, 236, 217)", "calc1"),
    "alimentos": ("rgb(143, 58, 42)", "rgb(245, 233, 223)", "calc1"),
}
with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (390, 1440):
        for course, (ink, soft, available) in palettes.items():
            page = browser.new_page(viewport={"width": width, "height": 900})
            page.add_init_script(f'localStorage.setItem("ufcPlanner:preferredCourse", "{course}")')
            page.goto(BASE + "/?curso=" + course)
            expect(page.locator("body")).to_have_attribute("data-course-theme", course)
            expect(page.locator(".term-title").first).to_have_css("border-bottom-color", ink)
            expect(page.locator("#optatives")).to_have_css("color", ink)
            expect(page.locator(".dot-available")).to_have_css("border-top-color", ink)
            card = page.locator(f'[data-course-id="{available}"]')
            expect(card).to_have_css("border-left-color", ink)
            card.click()
            expect(page.locator("#toggle")).to_have_css("color", ink)
            page.locator("#toggle").click()
            expect(card).to_have_css("border-left-color", "rgb(34, 169, 116)")
            if course == "alimentos":
                page.locator("#close").click()
                page.locator('[data-course-id=calc3]').click()
                expect(page.locator('[data-course-id=calc2]')).to_have_css("background-color", "rgb(254, 226, 226)")
            page.goto(BASE + "/")
            assert page.locator("body").get_attribute("data-course-theme") is None
            expect(page.locator(".course-search")).to_have_css("border-top-color", "rgb(29, 36, 82)")
            page.close()
        print(f"Cinco paletas, estados e início neutro confirmados em {width}px")
