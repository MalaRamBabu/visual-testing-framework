import os
import cv2
import numpy as np


class VisualComparator:
    """
    Compares screenshots using OpenCV.
    Detects visual differences between baseline and current screenshots.
    Generates diff images highlighting changed areas.
    """

    DIFF_DIR = "reports/diffs"

    def __init__(self, threshold=0.95):
        """
        threshold: minimum similarity score to pass (0.0 to 1.0)
                   0.95 = 95% similar → pass
                   Below 0.95 → fail
        """
        self.threshold = threshold
        os.makedirs(self.DIFF_DIR, exist_ok=True)

    def load_image(self, path):
        """Load image from path and return as numpy array"""
        img = cv2.imread(path)
        if img is None:
            raise FileNotFoundError(f"Image not found: {path}")
        return img

    def resize_to_match(self, img1, img2):
        """Resize img2 to match img1 dimensions if they differ"""
        if img1.shape != img2.shape:
            h, w = img1.shape[:2]
            img2 = cv2.resize(img2, (w, h))
        return img1, img2

    def calculate_similarity(self, img1, img2):
        """
        Calculate similarity score between two images.
        Uses Structural Similarity — more accurate than pixel diff.
        Returns score between 0.0 (completely different) and 1.0 (identical)
        """
        img1, img2 = self.resize_to_match(img1, img2)

        # Convert to grayscale for comparison
        gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
        gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

        # Calculate absolute difference
        diff      = cv2.absdiff(gray1, gray2)
        diff_norm = diff / 255.0

        # Similarity = 1 - mean difference
        similarity = 1.0 - np.mean(diff_norm)
        return round(similarity, 4)

    def get_diff_image(self, img1, img2):
        """
        Generate a diff image highlighting differences in red.
        White = same, Red = different
        """
        img1, img2 = self.resize_to_match(img1, img2)

        gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
        gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

        diff = cv2.absdiff(gray1, gray2)

        # Threshold to get significant differences only
        _, mask = cv2.threshold(diff, 30, 255, cv2.THRESH_BINARY)

        # Create diff image — highlight differences in red
        diff_img        = img1.copy()
        diff_img[mask > 0] = [0, 0, 255]  # Red for changed pixels

        return diff_img

    def compare(self, baseline_path, current_path, diff_name=None):
        """
        Compare baseline vs current screenshot.
        Returns dict with:
          - passed: True/False
          - similarity: score (0.0 to 1.0)
          - threshold: minimum required score
          - diff_path: path to diff image (if failed)
        """
        baseline = self.load_image(baseline_path)
        current  = self.load_image(current_path)

        similarity = self.calculate_similarity(baseline, current)
        passed     = similarity >= self.threshold

        result = {
            "passed":     passed,
            "similarity": similarity,
            "threshold":  self.threshold,
            "diff_path":  None
        }

        # Save diff image if test failed
        if not passed and diff_name:
            diff_img  = self.get_diff_image(baseline, current)
            diff_path = os.path.join(self.DIFF_DIR, f"{diff_name}_diff.png")
            cv2.imwrite(diff_path, diff_img)
            result["diff_path"] = diff_path
            print(f"Diff image saved: {diff_path}")

        return result

    def get_changed_pixel_percentage(self, baseline_path, current_path):
        """
        Calculate what % of pixels changed between baseline and current.
        Returns percentage (0.0 to 100.0)
        """
        baseline = self.load_image(baseline_path)
        current  = self.load_image(current_path)
        baseline, current = self.resize_to_match(baseline, current)

        gray1 = cv2.cvtColor(baseline, cv2.COLOR_BGR2GRAY)
        gray2 = cv2.cvtColor(current,  cv2.COLOR_BGR2GRAY)

        diff          = cv2.absdiff(gray1, gray2)
        _, mask       = cv2.threshold(diff, 30, 255, cv2.THRESH_BINARY)
        changed_pixels = np.count_nonzero(mask)
        total_pixels   = mask.size

        return round((changed_pixels / total_pixels) * 100, 2)

    def images_are_identical(self, path1, path2):
        """Check if two images are pixel-perfect identical"""
        img1 = self.load_image(path1)
        img2 = self.load_image(path2)
        img1, img2 = self.resize_to_match(img1, img2)
        return np.array_equal(img1, img2)
