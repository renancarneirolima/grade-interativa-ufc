import re
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(**chromium_options())
    for width in (320, 390, 800, 801, 1440):
        page = browser.new_page(viewport={"width": width, "height": 900})
        page.add_init_script('localStorage.setItem("ufcPlanner:preferredCourse", "alimentos")')

        def check(title, color="rgb(255, 255, 255)"):
            expect(title).to_be_visible()
            expect(title).to_have_css("-webkit-text-stroke-width", "0px")
            expect(title).to_have_css("color", color)
            expect(title).to_have_css("font-family", re.compile("^Bricolage"))

        page.goto(BASE + "/")
        check(page.locator("#home-title"), "rgb(29, 36, 82)")
        check(page.locator("#current-card strong"))
        # No índice o nome é texto corrido; nas capas volta a ser título sobre a arte.
        for title in page.locator("#explore-cards strong").all():
            expect(title).to_have_css("color", "rgb(23, 32, 54)")
        page.get_by_role("button", name="Ver em grade").click()
        for title in page.locator("#explore-cards strong").all():
            check(title)
        page.get_by_role("link", name="Engenharia de Alimentos", exact=True).click()
        check(page.locator("#planner-title"))
        expect(page.locator("#planner-eyebrow")).to_have_css("-webkit-text-stroke-width", "0px")
        expect(page.locator(".course .name").first).to_have_css("-webkit-text-stroke-width", "0px")
        assert page.evaluate("document.documentElement.scrollWidth") == width
        page.close()
        print(f"Títulos em Bricolage, sem contorno, em {width}px")
