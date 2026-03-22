import os
from playwright.sync_api import sync_playwright


class ScreenshotCapture:
    """
    Captures screenshots of web pages using Playwright.
    Saves to screenshots/ folder for comparison.
    """

    SCREENSHOTS_DIR = "screenshots"
    BASELINES_DIR   = "baselines"

    def __init__(self):
        os.makedirs(self.SCREENSHOTS_DIR, exist_ok=True)
        os.makedirs(self.BASELINES_DIR,   exist_ok=True)

    def capture_full_page(self, url, filename, browser_type="chromium"):
        """
        Navigate to URL and capture full page screenshot.
        Saves to screenshots/filename.png
        Returns path to saved screenshot.
        """
        path = os.path.join(self.SCREENSHOTS_DIR, f"{filename}.png")

        with sync_playwright() as p:
            browser = getattr(p, browser_type).launch(headless=True)
            context = browser.new_context(viewport={"width": 1280, "height": 720})
            page    = context.new_page()

            page.goto(url, wait_until="networkidle", timeout=30000)
            page.screenshot(path=path, full_page=True)

            browser.close()

        print(f"Screenshot saved: {path}")
        return path

    def capture_element(self, url, selector, filename, browser_type="chromium"):
        """
        Capture screenshot of a specific element on the page.
        Saves to screenshots/filename.png
        """
        path = os.path.join(self.SCREENSHOTS_DIR, f"{filename}.png")

        with sync_playwright() as p:
            browser = getattr(p, browser_type).launch(headless=True)
            context = browser.new_context(viewport={"width": 1280, "height": 720})
            page    = context.new_page()

            page.goto(url, wait_until="networkidle", timeout=30000)
            element = page.locator(selector)
            element.screenshot(path=path)

            browser.close()

        print(f"Element screenshot saved: {path}")
        return path

    def save_as_baseline(self, url, filename, browser_type="chromium"):
        """
        Capture and save screenshot as baseline reference image.
        Saves to baselines/filename.png
        Run this ONCE to create the baseline.
        """
        path = os.path.join(self.BASELINES_DIR, f"{filename}.png")

        with sync_playwright() as p:
            browser = getattr(p, browser_type).launch(headless=True)
            context = browser.new_context(viewport={"width": 1280, "height": 720})
            page    = context.new_page()

            page.goto(url, wait_until="networkidle", timeout=30000)
            page.screenshot(path=path, full_page=True)

            browser.close()

        print(f"Baseline saved: {path}")
        return path
