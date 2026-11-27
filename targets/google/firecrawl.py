"""Google Search - Firecrawl.

Firecrawl scrapes google.com/search directly, so each query from
queries.txt is turned into a search URL first.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  # noqa: E402

from urllib.parse import quote_plus


def build_request(query):
    """Firecrawl v2 /scrape. maxAge=0 + storeInCache=False keep every scrape live."""
    return {
        "method": "POST",
        "url": "https://api.firecrawl.dev/v2/scrape",
        "json": {
            "url": f"https://www.google.com/search?q={quote_plus(query)}&gl=us&hl=en",
            "formats": ["rawHtml"],
            "onlyMainContent": False,
            "maxAge": 0,
            "storeInCache": False,
            "timeout": 120000,
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=40_000,
        urls_file="queries.txt",
    )
