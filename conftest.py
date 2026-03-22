import os
import pytest
from utils.screenshot_capture import ScreenshotCapture
from utils.visual_comparator  import VisualComparator
from utils.baseline_manager   import BaselineManager


# ── Fixtures ──────────────────────────────────────────────────────────────────

@pytest.fixture(scope="session")
def capturer():
    """Shared screenshot capture instance"""
    return ScreenshotCapture()

@pytest.fixture(scope="session")
def comparator():
    """Shared visual comparator — 95% similarity threshold"""
    return VisualComparator(threshold=0.95)

@pytest.fixture(scope="session")
def loose_comparator():
    """Comparator with 85% threshold — for pages with dynamic content"""
    return VisualComparator(threshold=0.85)

@pytest.fixture(scope="session")
def baseline_mgr():
    """Shared baseline manager instance"""
    return BaselineManager()


# ── Test URLs ─────────────────────────────────────────────────────────────────

@pytest.fixture
def test_urls():
    return {
        "home":     "https://automationexercise.com",
        "products": "https://automationexercise.com/products",
        "login":    "https://automationexercise.com/login",
        "contact":  "https://automationexercise.com/contact_us",
    }


# ── Session Setup — Create Baselines if Missing ───────────────────────────────

@pytest.fixture(scope="session", autouse=True)
def create_baselines_if_missing():
    """
    Auto-runs before all tests.
    Creates baseline screenshots if they don't exist yet.
    First run = creates baselines.
    Subsequent runs = compares against baselines.
    """
    mgr       = BaselineManager()
    capturer  = ScreenshotCapture()

    pages = {
        "home_baseline":     "https://automationexercise.com",
        "login_baseline":    "https://automationexercise.com/login",
        "products_baseline": "https://automationexercise.com/products",
    }

    for name, url in pages.items():
        if not mgr.baseline_exists(name):
            print(f"\nCreating baseline: {name}")
            capturer.save_as_baseline(url, name)
        else:
            print(f"\nBaseline exists: {name}")
