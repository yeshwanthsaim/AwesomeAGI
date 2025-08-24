from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import selenium as scfg

def make_driver(headless: bool = True):
    opts = ChromeOptions()
    if headless:
        opts.add_argument("--headless=new")
    opts.add_argument(f"--window-size={scfg.window_width},{scfg.window_height}")
    driver = webdriver.Chrome(options=opts)
    driver.set_page_load_timeout(scfg.page_load_timeout)
    driver.implicitly_wait(scfg.implicit_wait)
    return driver

def wait_css(driver, selector: str, timeout: int = 15):
    return WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, selector))
    )
