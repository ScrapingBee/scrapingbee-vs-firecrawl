"""Zillow - ScrapingBee HTML API.

Settings: premium_proxy=true country_code=us render_js=false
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
            "premium_proxy": "true",
            "country_code": "us",
            "render_js": "false",
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=80_000,
        expect=["__NEXT_DATA__", "zpid", "hdpApp"],
        blocked_if=["captcha-delivery", "px-captcha"],
    )
