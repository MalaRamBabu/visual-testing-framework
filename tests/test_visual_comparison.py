import os
import pytest
import cv2
import numpy as np
from utils.visual_comparator import VisualComparator


class TestVisualComparison:
    """
    Test Suite 3: Visual Comparator Validation
    Tests the OpenCV comparison logic itself —
    verifies similarity scores, diff generation,
    and pixel change detection work correctly.
    """

    def test_identical_images_score_is_1(self, capturer, comparator):
        """TC-014: Two identical images return similarity score of 1.0"""
        path = capturer.capture_full_page(
            "https://automationexercise.com/login", "identical_test"
        )
        result = comparator.compare(path, path)
        assert result["similarity"] == 1.0, \
            f"Identical images should score 1.0, got {result['similarity']}"

    def test_identical_images_pass(self, capturer, comparator):
        """TC-015: Comparing identical images passes the test"""
        path   = capturer.capture_full_page(
            "https://automationexercise.com", "pass_test"
        )
        result = comparator.compare(path, path)
        assert result["passed"] is True, "Identical images should pass"

    def test_different_pages_have_low_similarity(self, capturer):
        """TC-016: Screenshots of different pages have low similarity score"""
        comp = VisualComparator(threshold=0.50)

        path_home  = capturer.capture_full_page(
            "https://automationexercise.com", "diff_home"
        )
        path_login = capturer.capture_full_page(
            "https://automationexercise.com/login", "diff_login"
        )
        result = comp.compare(path_home, path_login)

        # Different pages should be less than 90% similar
        assert result["similarity"] < 0.90, \
            f"Different pages too similar: {result['similarity']}"

    def test_similarity_score_is_between_0_and_1(self, capturer, comparator):
        """TC-017: Similarity score is always between 0.0 and 1.0"""
        path1  = capturer.capture_full_page(
            "https://automationexercise.com", "range_test1"
        )
        path2  = capturer.capture_full_page(
            "https://automationexercise.com/login", "range_test2"
        )
        result = comparator.compare(path1, path2)

        assert 0.0 <= result["similarity"] <= 1.0, \
            f"Similarity out of range: {result['similarity']}"

    def test_changed_pixel_percentage_for_identical(self, capturer):
        """TC-018: Identical images have 0% changed pixels"""
        comp = VisualComparator()
        path = capturer.capture_full_page(
            "https://automationexercise.com/login", "pixel_test"
        )
        changed = comp.get_changed_pixel_percentage(path, path)
        assert changed == 0.0, \
            f"Identical images should have 0% change, got {changed}%"

    def test_changed_pixel_percentage_for_different(self, capturer):
        """TC-019: Different pages have >0% changed pixels"""
        comp   = VisualComparator()
        path1  = capturer.capture_full_page(
            "https://automationexercise.com", "pixel_diff1"
        )
        path2  = capturer.capture_full_page(
            "https://automationexercise.com/login", "pixel_diff2"
        )
        changed = comp.get_changed_pixel_percentage(path1, path2)
        assert changed > 0, "Different pages should have changed pixels"

    def test_result_dict_has_required_keys(self, capturer, comparator):
        """TC-020: Comparison result contains all required keys"""
        path   = capturer.capture_full_page(
            "https://automationexercise.com", "keys_test"
        )
        result = comparator.compare(path, path)

        for key in ["passed", "similarity", "threshold", "diff_path"]:
            assert key in result, f"Missing key in result: {key}"

    def test_images_are_identical_method(self, capturer, comparator):
        """TC-021: images_are_identical returns True for same image"""
        path = capturer.capture_full_page(
            "https://automationexercise.com/login", "identical_check"
        )
        assert comparator.images_are_identical(path, path), \
            "Same image should be detected as identical"
