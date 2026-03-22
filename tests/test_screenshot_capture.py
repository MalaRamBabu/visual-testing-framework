import os
import pytest


class TestScreenshotCapture:
    """
    Test Suite 2: Screenshot Capture Validation
    Validates that screenshots are captured correctly,
    saved to right location, and are valid image files.
    """

    def test_screenshot_file_is_created(self, capturer):
        """TC-006: Screenshot file is created after capture"""
        path = capturer.capture_full_page(
            "https://automationexercise.com", "test_created"
        )
        assert os.path.exists(path), f"Screenshot file not found: {path}"

    def test_screenshot_file_has_png_extension(self, capturer):
        """TC-007: Screenshot file is saved as .png"""
        path = capturer.capture_full_page(
            "https://automationexercise.com/login", "test_extension"
        )
        assert path.endswith(".png"), f"Expected .png file, got: {path}"

    def test_screenshot_file_is_not_empty(self, capturer):
        """TC-008: Screenshot file is not empty (has content)"""
        path     = capturer.capture_full_page(
            "https://automationexercise.com", "test_size"
        )
        filesize = os.path.getsize(path)
        assert filesize > 0, f"Screenshot file is empty: {path}"

    def test_screenshot_file_has_minimum_size(self, capturer):
        """TC-009: Screenshot file is larger than 10KB (valid image)"""
        path     = capturer.capture_full_page(
            "https://automationexercise.com", "test_min_size"
        )
        filesize = os.path.getsize(path)
        assert filesize > 10_000, \
            f"Screenshot too small ({filesize} bytes) — likely invalid"

    def test_screenshot_is_valid_image(self, capturer):
        """TC-010: Captured file is a valid readable image"""
        import cv2
        path = capturer.capture_full_page(
            "https://automationexercise.com/login", "test_valid_img"
        )
        img = cv2.imread(path)
        assert img is not None, f"OpenCV could not read image: {path}"

    def test_screenshot_has_correct_dimensions(self, capturer):
        """TC-011: Screenshot has expected width of 1280px"""
        import cv2
        path = capturer.capture_full_page(
            "https://automationexercise.com", "test_dimensions"
        )
        img    = cv2.imread(path)
        height, width = img.shape[:2]
        assert width == 1280, f"Expected width 1280, got {width}"

    def test_multiple_page_screenshots_all_created(self, capturer, test_urls):
        """TC-012: Screenshots captured for multiple pages"""
        for name, url in test_urls.items():
            path = capturer.capture_full_page(url, f"multi_{name}")
            assert os.path.exists(path), \
                f"Screenshot missing for {name}: {path}"

    def test_baseline_is_created_correctly(self, capturer):
        """TC-013: Baseline screenshot is saved in baselines folder"""
        path = capturer.save_as_baseline(
            "https://automationexercise.com/contact_us", "contact_baseline"
        )
        assert os.path.exists(path), f"Baseline not created: {path}"
        assert "baselines" in path, "Baseline not saved in baselines folder"
