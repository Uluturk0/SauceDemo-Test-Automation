import pytest
import os
import json
import uuid
from datetime import datetime
from pathlib import Path
from selenium import webdriver
# Browser option imports
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

# --- 1. CLI OPTIONS ---
def pytest_addoption(parser):
    """
    Adds command-line options.

    Example usage:
    pytest --browser=firefox --headless=true
    """
    parser.addoption("--browser", action="store", default="chrome", help="Browser: chrome, firefox, edge")
    parser.addoption("--headless", action="store_true", help="Run tests in headless mode (recommended for CI)")

# --- 2. REPORTING & FOLDER SETUP ---
@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    """
    Creates daily report structure:

    reports/
        YYYY-MM-DD/
            report_HH-MM.html
            screenshots/
    """

    base_dir = Path("reports")
    today = datetime.now().strftime("%Y-%m-%d")
    timestamp = datetime.now().strftime("%H-%M")

    daily_dir = base_dir / today
    screenshot_dir = daily_dir / "screenshots"

    daily_dir.mkdir(parents=True, exist_ok=True)
    screenshot_dir.mkdir(parents=True, exist_ok=True)

    # Set HTML report path
    report_file = daily_dir / f"report_{timestamp}.html"
    config.option.htmlpath = str(report_file)

    # Store runtime info
    config._report_dir = daily_dir
    config._screenshot_dir = screenshot_dir

    os.environ["TEST_BROWSER"] = config.getoption("--browser")

def pytest_html_report_title(report):
    """Customizes the HTML report title."""
    report.title = "SauceDemo Automation Report"

@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
    """Cleans up and adds custom info to the report summary."""
    metadata.pop("JAVA_HOME", None)
    metadata.pop("Plugins", None)
    metadata["Project"] = "SauceDemo E2E Framework"
    metadata["Tester"] = "Omer Uluturk"
    metadata["Browser"] = os.environ.get("TEST_BROWSER", "Chrome").upper()


# --- 3. FIXTURES ---

# TEST DATA FIXTURE
@pytest.fixture(scope="session")
def test_data():
    """
    Loads JSON data once.
    Much faster than loading before every test.
    """
    with open("data/test_data.json", "r") as f:
        return json.load(f)

# BROWSER FACTORY
def create_chrome_driver(headless: bool):
    options = ChromeOptions()

    args = [
        "--start-maximized",
        "--disable-notifications",
        "--incognito",
        "--disable-infobars",
        "--disable-dev-shm-usage",
        "--no-sandbox"
    ]

    if headless:
        options.add_argument("--headless=new")

    for arg in args:
        options.add_argument(arg)

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.default_content_setting_values.notifications": 2
    }

    options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(options=options)
    return driver


def create_firefox_driver(headless: bool):
    options = FirefoxOptions()

    if headless:
        options.add_argument("-headless")

    options.set_preference("dom.webnotifications.enabled", False)
    options.set_preference("signon.rememberSignons", False)

    driver = webdriver.Firefox(options=options)
    driver.maximize_window()
    return driver


def create_edge_driver(headless: bool):
    options = EdgeOptions()

    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("-inprivate")

    if headless:
        options.add_argument("--headless=new")

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    }

    options.add_experimental_option("prefs", prefs)

    driver = webdriver.Edge(options=options)
    return driver

# DRIVER FIXTURE
@pytest.fixture(scope="function")
def setup_driver(request):
    """
    Central driver fixture.

    Uses browser factory pattern to create drivers.
    Function scoped → Parallel safe
    Guarantees driver.quit() even if test crashes.
    """

    browser = request.config.getoption("--browser").lower()
    headless = request.config.getoption("--headless")

    if browser == "chrome":
        driver = create_chrome_driver(headless)

    elif browser == "firefox":
        driver = create_firefox_driver(headless)

    elif browser == "edge":
        driver = create_edge_driver(headless)

    else:
        raise ValueError(f"Unsupported browser: {browser}")

    yield driver
    driver.quit()


# --- 4. SCREENSHOT ON FAILURE ---
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    On failure:
    - Save PNG file physically
    - Add clickable link to HTML report
    - Parallel safe (xdist supported)
    """

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("setup_driver", None)

        if driver:

            screenshot_dir = item.config._screenshot_dir

            timestamp = datetime.now().strftime("%H-%M-%S")
            unique_id = uuid.uuid4().hex[:6]
            worker_id = os.getenv("PYTEST_XDIST_WORKER", "master")

            test_name = item.name.replace("/", "_").replace(" ", "_")

            filename = f"{test_name}_{worker_id}_{timestamp}_{unique_id}.png"
            filepath = screenshot_dir / filename

            driver.save_screenshot(str(filepath))

            # Relative path for HTML linking
            relative_path = os.path.relpath(filepath, item.config._report_dir)

            from pytest_html import extras

            extra = getattr(report, "extra", [])
            extra.append(extras.url(relative_path, name="📸 Screenshot"))
            report.extra = extra