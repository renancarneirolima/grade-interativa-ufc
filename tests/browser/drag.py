"""Arraste entre semestres com mouse e toque, inclusive na borda da tela."""
from browser_support import BASE, chromium_options
from playwright.sync_api import expect, sync_playwright


def drag_with_touch(page, source, target, width):
    session = page.context.new_cdp_session(page)

    def touch(event, x=None, y=None):
        points = [] if x is None else [{"x": x, "y": y}]
        session.send("Input.dispatchTouchEvent", {"type": "touch" + event, "touchPoints": points})

    def center(card):
        rect = card.bounding_box()
        return rect["x"] + rect["width"] / 2, rect["y"] + rect["height"] / 2

    touch("Start", *center(source))
    expect(page.locator(".course.touch-moving")).to_be_visible()
    x, y = center(target)
    if x >= width:
        # A tela de 320 px exibe só o começo do semestre seguinte.
        touch("Move", width - 32, y)
        page.wait_for_function("document.getElementById('grid').scrollLeft >= 112")
        x, y = center(target)
    touch("Move", x, y)
    touch("End")


with sync_playwright() as playwright:
    browser = playwright.chromium.launch(**chromium_options())
    for width in (320, 390, 1440):
        page = browser.new_page(viewport={"width": width, "height": 844}, has_touch=width < 800)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.add_init_script('localStorage.setItem("ufcPlanner:preferredCourse", "computacao")')
        page.goto(BASE + "/?curso=computacao")
        first = page.locator("[data-course-id=calc1]")
        second = page.locator("[data-course-id=calc2]")
        if width < 800:
            drag_with_touch(page, first, second, width)
        else:
            first.drag_to(second)
        moved = page.locator('.term[data-semester="2"] [data-course-id=calc1]')
        expect(moved).to_be_visible()
        page.reload()
        expect(moved).to_be_visible()
        assert not errors, errors
        page.close()
        print(f"OK: arraste e recarga em {width}px")
    browser.close()
