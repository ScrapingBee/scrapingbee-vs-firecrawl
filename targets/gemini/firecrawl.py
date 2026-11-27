"""Gemini - Firecrawl.

prompt has to be typed into the composer
and submitted with Enter.

Reads chatgpt/prompts.txt so both AI endpoints answer the same prompts.

"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2]))
from common import run  # noqa: E402


def build_request(prompt):
    """Firecrawl v2 /scrape with browser actions. Totals exactly 60s of waiting."""
    return {
        "method": "POST",
        "url": "https://api.firecrawl.dev/v2/scrape",
        "json": {
            "url": "https://gemini.google.com/app",
            "formats": ["markdown"],
            "onlyMainContent": False,
            "waitFor": 2000,
            "actions": [
                {"type": "wait", "milliseconds": 5000},
                {"type": "click", "selector": "div[contenteditable=true], rich-textarea div.ql-editor, textarea"},
                {"type": "write", "text": prompt},
                {"type": "wait", "milliseconds": 1000},
                {"type": "press", "key": "Enter"},
                # One wait action is capped at 30s, so the post-Enter budget is split.
                {"type": "wait", "milliseconds": 30000},
                {"type": "wait", "milliseconds": 22000},
            ],
            "maxAge": 0,
            "storeInCache": False,
            "timeout": 120000,
        },
    }


if __name__ == "__main__":
    run(
        __file__,
        build_request,
        min_bytes=1_000,
        # The heading Gemini puts above its reply. Absent while the page still
        # shows "Searching the web" / "Stop response", which is exactly the
        # half-finished capture we want to count as a failure.
        expect=["Gemini said"],
        urls_file="../chatgpt/prompts.txt",
    )
