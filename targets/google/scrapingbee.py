"""Google Search - ScrapingBee dedicated Google API.

Input is queries.txt (one search query per line), not URLs.

"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  # noqa: E402


def build_request(query):
    """Exactly the call that was verified by hand."""
    return {
        "method": "GET",
        "url": "https://app.scrapingbee.com/api/v1/google",
        "params": {
            "search": query,
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=2_000,
        require_json=["organic_results"],
        urls_file="queries.txt",
    )
