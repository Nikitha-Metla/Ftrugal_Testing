import json
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

PROJECT_DIR = Path(__file__).resolve().parent


@pytest.fixture
def driver():
    """Create a fresh Chrome session for each test."""
    options = Options()
    # Keep the browser visible for the walkthrough. Uncomment for headless runs:
    # options.add_argument("--headless=new")
    options.add_argument("--start-maximized")
    browser = webdriver.Chrome(options=options)  # Selenium Manager handles driver
    browser.implicitly_wait(0)  # use explicit waits only
    yield browser
    browser.quit()


@pytest.fixture
def negative_login_cases():
    data_path = PROJECT_DIR / "test_data.json"
    with data_path.open(encoding="utf-8") as file:
        return json.load(file)["negative_login_cases"]


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach a screenshot to the test report whenever a test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        browser = item.funcargs.get("driver")
        if browser:
            screenshot_dir = PROJECT_DIR / "screenshots"
            screenshot_dir.mkdir(exist_ok=True)
            screenshot_path = screenshot_dir / f"{item.name}.png"
            browser.save_screenshot(str(screenshot_path))
            # Also attach screenshot to pytest-html report when available.
            plugin = item.config.pluginmanager.getplugin("html")
            if plugin:
                extras = getattr(report, "extras", [])
                extras.append(plugin.extras.image(str(screenshot_path)))
                report.extras = extras
