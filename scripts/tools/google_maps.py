"""Google Maps helpers (directions links)."""
from urllib.parse import urlencode, quote_plus

def build_directions_url(dest_address: str, origin: str | None = None, mode: str = "driving") -> str:
    base = "https://www.google.com/maps/dir/"
    if origin:
        return f"{base}{quote_plus(origin)}/{quote_plus(dest_address)}/data=!3m1!4b1?{urlencode({'travelmode': mode})}"
    return f"{base}{quote_plus(dest_address)}/data=!3m1!4b1?{urlencode({'travelmode': mode})}"
