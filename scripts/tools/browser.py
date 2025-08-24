"""Browser utilities: Selenium driver creation and helpers."""
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import selenium as scfg

def make_driver(headless: bool = True) -> webdriver.Chrome:
    """Create and return a configured Chrome WebDriver.

    Args:
        headless: run without visible browser window.

    Returns:
        webdriver.Chrome
    """
    opts = ChromeOptions()
    if headless:
        opts.add_argument("--headless=new")
    opts.add_argument(f"--window-size={scfg.window_width},{scfg.window_height}")
    opts.add_argument("--disable-gpu")
    opts.add_argument("--no-sandbox")
    driver = webdriver.Chrome(options=opts)
    driver.set_page_load_timeout(scfg.page_load_timeout)
    driver.implicitly_wait(scfg.implicit_wait)
    return driver

def wait_css(driver, selector: str, timeout: int = 15):
    """Wait for a CSS selector to appear and return the element."""
    return WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, selector))
    )

def wait_any_css(driver, selectors, timeout: int = 15):
    """Wait for any of several selectors; return first that appears."""
    for sel in selectors:
        try:
            return wait_css(driver, sel, timeout)
        except Exception:
            continue
    raise TimeoutError(f"None of selectors appeared: {selectors}")
