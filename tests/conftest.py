import pytest
import allure
from selenium import webdriver
from utils.driver_manager import get_driver

@pytest.fixture(scope="function", autouse=True)
def setup(request):
    driver = get_driver()
    request.cls.driver = driver
    yield
    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Execute all other hooks to obtain the report object
    outcome = yield
    rep = outcome.get_result()

    # Check if the test failed
    if rep.when == "call" and rep.failed:
        # Check if driver is available in the test class
        driver = getattr(item.instance, "driver", None)
        if driver:
            allure.attach(
                driver.get_screenshot_as_png(),
                name="Screenshot_on_Failure",
                attachment_type=allure.attachment_type.PNG
            )