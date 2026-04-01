import pytest
from utils.driver_setup import get_driver

@pytest.fixture
def driver():
    driver = get_driver()
    yield driver
    driver.quit()

# Hook for screenshot on failure
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            driver.save_screenshot("failure.png")