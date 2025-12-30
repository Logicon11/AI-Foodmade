from playwright.sync_api import sync_playwright

def verify_mobile_layout():
    with sync_playwright() as p:
        # Use a mobile device emulation
        iphone_12 = p.devices['iPhone 12']
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(**iphone_12)
        page = context.new_page()

        # Go to the local server
        page.goto("http://localhost:8000/index.html")

        # Wait a bit for things to load (though spline might take longer, we care about layout)
        page.wait_for_timeout(2000)

        # Check if header height is applied (visual check via screenshot)
        # We can also check computed style
        header = page.locator('header')
        box = header.bounding_box()
        print(f"Header height: {box['height']}")

        # Check pointer-events on spline-viewer
        spline_viewer = page.locator('spline-viewer')
        pointer_events = spline_viewer.evaluate("element => getComputedStyle(element).pointerEvents")
        print(f"Spline viewer pointer-events: {pointer_events}")

        # Take screenshot
        page.screenshot(path="verification/mobile_layout.png")

        browser.close()

if __name__ == "__main__":
    verify_mobile_layout()
