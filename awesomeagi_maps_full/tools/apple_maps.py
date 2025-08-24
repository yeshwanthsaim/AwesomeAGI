from typing import List, Dict, Optional
from urllib.parse import urlencode
import time
from selenium.webdriver.common.by import By

BASE = "https://maps.apple.com/"

def build_search_url(query: str, city: Optional[str] = None) -> str:
    params = {"q": query}
    if city:
        params["near"] = city
    return f"{BASE}?{urlencode(params)}"

def parse_result_card(elem) -> Dict:
    text = elem.text.split("\n")
    name = text[0].strip() if text else None
    return {"name": name, "raw": elem.text}

def run_search(driver, query: str, city: Optional[str], max_results: int = 10) -> List[Dict]:
    url = build_search_url(query, city=city)
    driver.get(url)
    time.sleep(5)
    results = []
    cards = driver.find_elements(By.CSS_SELECTOR, "[role='listitem'], a")
    for c in cards[:max_results]:
        results.append(parse_result_card(c))
    return results
