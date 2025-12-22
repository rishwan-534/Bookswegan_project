import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from utils.config_reader import ConfigReader


def get_driver():
    # 1. Load the merged configuration (Global + Environment)
    config = ConfigReader.read_config()

    browser_name = config.get("browser", "chrome").lower()
    headless_mode = config.get("headless", False)

    driver = None

    # 2. Chrome Setup
    if browser_name == "chrome":
        options = ChromeOptions()
        if headless_mode:
            options.add_argument("--headless")

        # Stability options
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--start-maximized")
        options.add_argument("--disable-infobars")
        options.add_argument("--disable-extensions")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

    # 3. Firefox Setup
    elif browser_name == "firefox":
        options = FirefoxOptions()
        if headless_mode:
            options.add_argument("--headless")
            options.add_argument("--width=1920")
            options.add_argument("--height=1080")

        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)

    else:
        raise Exception(f"Browser '{browser_name}' is not supported. Check config.yaml")

    # 4. Apply Configuration Settings
    if not headless_mode:
        driver.maximize_window()

    # Set Implicit Wait from the environment config
    timeout = config.get("timeout", 10)
    driver.implicitly_wait(timeout)

    # Optional: Attach base_url to driver object for easy access in tests
    driver.base_url = config.get("base_url")

    return driver