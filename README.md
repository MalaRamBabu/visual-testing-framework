# Visual Testing Framework

A visual regression testing framework using **Playwright + OpenCV + Python**, detecting UI changes automatically by comparing screenshots against saved baselines.

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.11 | Programming language |
| Playwright | Browser automation & screenshot capture |
| OpenCV | Image comparison & diff generation |
| NumPy | Pixel-level array operations |
| PyTest | Test framework |
| GitHub Actions | CI/CD pipeline |

---

## How It Works

```
Step 1: Capture baseline screenshots  (first run only)
Step 2: Capture current screenshots   (every test run)
Step 3: Compare using OpenCV          (similarity score)
Step 4: Pass if ≥ 95% similar        (fail = save diff image)
Step 5: Diff image shows red areas    (where UI changed)
```

---

## Project Structure

```
visual_testing_framework/
├── utils/
│   ├── screenshot_capture.py  # Playwright screenshot utility
│   ├── visual_comparator.py   # OpenCV image comparison
│   └── baseline_manager.py    # Baseline create/update/delete
├── tests/
│   ├── test_visual_regression.py  # 5 test cases
│   ├── test_screenshot_capture.py # 8 test cases
│   └── test_visual_comparison.py  # 8 test cases
├── baselines/     # Reference screenshots (auto-created)
├── screenshots/   # Current run screenshots (auto-created)
├── reports/
│   └── diffs/     # Diff images for failed tests
├── .github/workflows/
│   └── visual_tests.yml
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## Test Coverage

| Suite | Tests | What is Validated |
|---|---|---|
| Visual Regression | 5 | Baseline vs current comparison |
| Screenshot Capture | 8 | File creation, size, dimensions |
| Visual Comparison | 8 | Similarity scores, pixel diff |
| **Total** | **21** | |

---

## Setup & Run

### 1. Clone the repository
```bash
git clone https://github.com/MalaRamBabu/visual-testing-framework.git
cd visual-testing-framework
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
playwright install chromium
```

### 3. Run all tests
```bash
pytest
```
First run automatically creates baseline screenshots, then compares.

### 4. Update baselines (after intentional UI changes)
```python
from utils.baseline_manager import BaselineManager
mgr = BaselineManager()
mgr.promote_to_baseline("home_baseline")
```

---

## CI/CD — GitHub Actions
Screenshots, baselines, and HTML reports are uploaded as artifacts after every run.

---

## Author

**Mala Ram Babu**
Senior QA Automation Engineer | 4+ Years Experience
[LinkedIn](https://www.linkedin.com/in/mala-ram-babu) | [GitHub](https://github.com/MalaRamBabu)
