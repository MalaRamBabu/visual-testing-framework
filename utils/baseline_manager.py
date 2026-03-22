import os
import shutil


class BaselineManager:
    """
    Manages baseline screenshots.
    Handles creation, updating, and checking of baselines.
    """

    BASELINES_DIR   = "baselines"
    SCREENSHOTS_DIR = "screenshots"

    def __init__(self):
        os.makedirs(self.BASELINES_DIR,   exist_ok=True)
        os.makedirs(self.SCREENSHOTS_DIR, exist_ok=True)

    def baseline_exists(self, name):
        """Check if a baseline image exists"""
        path = os.path.join(self.BASELINES_DIR, f"{name}.png")
        return os.path.exists(path)

    def get_baseline_path(self, name):
        """Get full path to baseline image"""
        return os.path.join(self.BASELINES_DIR, f"{name}.png")

    def get_screenshot_path(self, name):
        """Get full path to screenshot image"""
        return os.path.join(self.SCREENSHOTS_DIR, f"{name}.png")

    def promote_to_baseline(self, name):
        """
        Promote current screenshot to become the new baseline.
        Use this when UI changes are intentional and you want to update baseline.
        """
        src  = self.get_screenshot_path(name)
        dest = self.get_baseline_path(name)

        if not os.path.exists(src):
            raise FileNotFoundError(f"Screenshot not found: {src}")

        shutil.copy2(src, dest)
        print(f"Promoted to baseline: {dest}")
        return dest

    def list_baselines(self):
        """List all available baseline images"""
        if not os.path.exists(self.BASELINES_DIR):
            return []
        return [
            f.replace(".png", "")
            for f in os.listdir(self.BASELINES_DIR)
            if f.endswith(".png")
        ]

    def delete_baseline(self, name):
        """Delete a specific baseline image"""
        path = self.get_baseline_path(name)
        if os.path.exists(path):
            os.remove(path)
            print(f"Deleted baseline: {path}")
        else:
            print(f"Baseline not found: {path}")
