import pytest
import os


class TestVisualRegression:
    """
    Test Suite 1: Visual Regression Testing
    Compares current page screenshots against saved baselines.
    Detects unintended UI changes automatically.
    """

    def test_home_page_matches_baseline(
        self, capturer, comparator, baseline_mgr
    ):
        """TC-001: Home page visual appearance matches baseline"""
        # Capture current screenshot
        current_path  = capturer.capture_full_page(
            "https://automationexercise.com", "home_current"
        )
        baseline_path = baseline_mgr.get_baseline_path("home_baseline")

        result = comparator.compare(
            baseline_path, current_path, diff_name="home"
        )

        assert result["passed"], (
            f"Home page visual regression detected!\n"
            f"Similarity: {result['similarity']} "
            f"(required: {result['threshold']})\n"
            f"Diff saved: {result['diff_path']}"
        )

    def test_login_page_matches_baseline(
        self, capturer, comparator, baseline_mgr
    ):
        """TC-002: Login page visual appearance matches baseline"""
        current_path  = capturer.capture_full_page(
            "https://automationexercise.com/login", "login_current"
        )
        baseline_path = baseline_mgr.get_baseline_path("login_baseline")

        result = comparator.compare(
            baseline_path, current_path, diff_name="login"
        )

        assert result["passed"], (
            f"Login page visual regression detected!\n"
            f"Similarity: {result['similarity']} "
            f"(required: {result['threshold']})"
        )

    def test_products_page_matches_baseline(
        self, capturer, loose_comparator, baseline_mgr
    ):
        """TC-003: Products page visual appearance matches baseline (85% threshold)"""
        # Products page has dynamic content so we use loose comparator (85%)
        current_path  = capturer.capture_full_page(
            "https://automationexercise.com/products", "products_current"
        )
        baseline_path = baseline_mgr.get_baseline_path("products_baseline")

        result = loose_comparator.compare(
            baseline_path, current_path, diff_name="products"
        )

        assert result["passed"], (
            f"Products page visual regression detected!\n"
            f"Similarity: {result['similarity']} "
            f"(required: {result['threshold']})"
        )

    def test_home_page_similarity_score_above_90(
        self, capturer, baseline_mgr
    ):
        """TC-004: Home page similarity score is above 90%"""
        from utils.visual_comparator import VisualComparator
        comp = VisualComparator(threshold=0.90)

        current_path  = capturer.capture_full_page(
            "https://automationexercise.com", "home_current2"
        )
        baseline_path = baseline_mgr.get_baseline_path("home_baseline")
        result        = comp.compare(baseline_path, current_path)

        assert result["similarity"] >= 0.90, (
            f"Similarity too low: {result['similarity']}"
        )

    def test_two_screenshots_of_same_page_are_similar(self, capturer, comparator):
        """TC-005: Two screenshots of same page taken back-to-back are highly similar"""
        path1 = capturer.capture_full_page(
            "https://automationexercise.com/login", "login_shot1"
        )
        path2 = capturer.capture_full_page(
            "https://automationexercise.com/login", "login_shot2"
        )

        result = comparator.compare(path1, path2, diff_name="login_consistency")
        assert result["passed"], (
            f"Same page shots differ: {result['similarity']}"
        )
