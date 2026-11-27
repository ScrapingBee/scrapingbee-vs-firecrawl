"""Amazon (HTML API) - Firecrawl.

Location US / en-US, raw HTML, cache disabled.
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
            "location": {"country": "US", "languages": ["en-US"]},
            "maxAge": 0,
            "storeInCache": False,
            "timeout": 120000,
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=100_000,
        expect=["productTitle", "add-to-cart"],
        blocked_if=["api-services-support@amazon.com", "to discuss automated access"],
    )
