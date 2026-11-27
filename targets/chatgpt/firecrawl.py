"""ChatGPT - Firecrawl.

"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  # noqa: E402

from urllib.parse import quote_plus


def build_request(prompt):
    """Firecrawl v2 /scrape. maxAge=0 + storeInCache=False keep every scrape live.

    Without maxAge=0 Firecrawl happily serves a cached copy of someone else's
    answer to the same prompt, which would not be a scrape at all.
    """
    return {
        "method": "POST",
        "url": "https://api.firecrawl.dev/v2/scrape",
        "json": {
            "url": f"https://chatgpt.com/?q={quote_plus(prompt)}",
            "formats": ["html"],
            "onlyMainContent": False,
            "waitFor": 25000,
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
        # Only present once ChatGPT has started answering. The login-wall shell
        # alone is ~130 KB, so size cannot tell a real answer from a dead page.
        expect=["data-assistant-markdown-root"],
        urls_file="prompts.txt",
    )
