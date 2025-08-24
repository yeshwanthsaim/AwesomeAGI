"""Apple Maps automation & parsing via Selenium.

Selectors are best-effort and include fallbacks as Apple Maps UI may change.
If parsing becomes unstable in your region, consider using URL parameters for search.
"""
from typing import List, Dict, Optional
from urllib.parse import urlencode
import time

from selenium.webdriver.common.by import By

BASE = "https://maps.apple.com/"

def build_search_url(query: str, city: Optional[str] = None, lat: Optional[float] = None, lon: Optional[float] = None) -> str:
    """Constructs a search URL for Apple Maps."""
    params = {"q": query}
    if city:
        params["near"] = city
    # Note: If Apple adds/changes params, adapt here.
    return f"{BASE}?{urlencode(params)}"

def parse_result_card(elem) -> Dict:
    """Attempt to parse a single search result card element."""
    text = elem.text.split("\n")
    name = text[0].strip() if text else None
    address = None
    rating = None
    for line in text[1:]:
        if any(ch.isdigit() for ch in line) and "," in line:
            address = line.strip()
        if "★" in line or "ratings" in line.lower():
            rating = line.strip()
    href = None
    try:
        link = elem.find_element(By.CSS_SELECTOR, "a")
        href = link.get_attribute("href")
    except Exception:
        pass
    return {"name": name, "address": address, "rating": rating, "url": href}

def run_search(driver, query: str, city: Optional[str], max_results: int = 10) -> List[Dict]:
    """Open Apple Maps with a query and return parsed results.

    Strategy:
    - Load URL with query (&near=city if provided) for stability.
    - Wait a bit for the results list to render.
    - Collect visible result cards; parse heuristically.
    """
    url = build_search_url(query, city=city)
    driver.get(url)
    time.sleep(5)  # allow dynamic content to settle; tune as needed

    results = []
    # Try several possible containers Apple Maps may use for list results
    candidate_lists = [
        ("ul", "li"),                   # list-based layout
        ("section[role='list']", "a"),  # ARIA list
        ("div[role='list']", "div[role='listitem']"),
    ]

    for list_sel, item_sel in candidate_lists:
        try:
            containers = driver.find_elements(By.CSS_SELECTOR, list_sel)
            for cont in containers:
                items = cont.find_elements(By.CSS_SELECTOR, item_sel)
                for it in items:
                    card = parse_result_card(it)
                    if card.get("name"):
                        results.append(card)
                        if len(results) >= max_results:
                            return results
        except Exception:
            continue

    # Fallback: try generic cards
    try:
        cards = driver.find_elements(By.CSS_SELECTOR, "[data-testid*='result'], [role='listitem']")
        for c in cards:
            card = parse_result_card(c)
            if card.get("name"):
                results.append(card)
                if len(results) >= max_results:
                    break
    except Exception:
        pass
    return results
