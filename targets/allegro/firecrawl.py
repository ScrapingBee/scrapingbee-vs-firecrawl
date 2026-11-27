"""Allegro (PL) - Firecrawl.

Location PL / pl-PL, raw HTML, cache disabled.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  # noqa: E402


def build_request(url):
    """Firecrawl v2 /scrape. maxAge=0 + storeInCache=False keep every scrape live."""
    return {
        "method": "POST",
        "url": "https://api.firecrawl.dev/v2/scrape",
        "json": {
            "url": url,
            "formats": ["rawHtml"],
            "onlyMainContent": False,
            "location": {"country": "PL", "languages": ["pl-PL"]},
            "maxAge": 0,
            "storeInCache": False,
            "timeout": 120000,
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=80_000,
        expect=["offerId", "dodaj do koszyka", "application/ld+json"],
        blocked_if=["potwierdz, ze nie jestes robotem"],
    )
