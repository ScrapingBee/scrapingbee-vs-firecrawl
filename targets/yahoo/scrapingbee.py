"""Yahoo Search (US) - ScrapingBee HTML API.

Settings : stealth_proxy=true country_code=us block_resources=false
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  # noqa: E402


def build_request(url):
    """Exactly the call that was verified by hand, with the URL swapped in."""
    return {
        "method": "GET",
        "url": "https://app.scrapingbee.com/api/v1",
        "params": {
            "url": url,
            "stealth_proxy": "true",
            "country_code": "us",
            "block_resources": "false",
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=40_000,
        expect=["algo", "searchCenterMiddle"],
    )
