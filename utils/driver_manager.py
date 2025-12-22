import yaml
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager


def get_driver():
    # 1. Load Configuration
    # Using absolute path to ensure file is found regardless of where pytest is run
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    config_path = os.path.join(base_path, "config", "config.yaml")

    with open(config_path, "r") as file:
        config = yaml.safe_load(file)

    browser_name = config.get("browser", "chrome").lower()
    headless_mode = config.get("headless", False)

    driver = None

    # 2. Chrome Setup
    if browser_name == "chrome":
        options = ChromeOptions()
        if headless_mode:
            options.add_argument("--headless")

        # Standard options for stability
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--start-maximized")
        options.add_argument("--disable-infobars")
        options.add_argument("--disable-extensions")

        # CI/CD specific options (fixes common Jenkins/Docker crashes)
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
        raise Exception(f"Browser '{browser_name}' is not supported. Please update config.yaml")

    # 4. Global Settings
    # If not headless, maximize (redundant for Chrome due to options, but good for safety)
    if not headless_mode:
        driver.maximize_window()

    driver.implicitly_wait(config.get("implicit_wait", 10))

    return driver