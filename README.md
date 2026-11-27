# ScrapingBee vs Firecrawl benchmark

One folder per target. Inside each: `urls.txt`, a `scrapingbee.py` and a
`firecrawl.py`. Each script holds request settings for that target and fires
it at every URL in the list.

```
targets/zillow/
  urls.txt          <- the 1000 URLs (one per line)
  scrapingbee.py    <- premium_proxy=true, country_code=us, render_js=false
  firecrawl.py      <- v2/scrape, rawHtml, location US, cache off
```

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env     # paste the two API keys in
```

API Keys in `.env`

## Run

```bash
.venv/bin/python targets/zillow/scrapingbee.py
.venv/bin/python targets/zillow/firecrawl.py
```

Useful flags:

```bash
--limit 50           # only the first 50 URLs (test before the full 1000)
--concurrency 5      # parallel requests (default: 10 SB, 5 FC)
--dry-run            # print the request, send nothing
--urls other.txt     # use a different URL list
--abort-after 0      # disable the early-abort rule
--retries 1          # retry a failed URL once 
--retry-delay 2      # seconds to wait before the retry
```

Run everything:

```bash
.venv/bin/python run_all.py                 # every target, both providers
.venv/bin/python run_all.py --provider firecrawl --limit 100
```

## What you get

Each run writes `results/<target>_<provider>_<timestamp>/`:

| file | what's in it |
|---|---|
| `summary.json` | success rate, latency p50/p90/p95/p99, avg size, failure reasons |
| `requests.jsonl` | one line per request: status, latency, bytes, failure reason, credits |
| `request.json` | the exact request that was sent |
| `samples/` | first 10 successful responses, for judging content quality by eye |

And a summary in the terminal:

```
  success     947/1000  (94.7%)
  latency     p50 1832ms   p95 4210ms
  avg size    412 KB
  failures    blocked: 38, thin_content: 15
```

**Early abort:** if the first 100 requests all fail, the run stops instead of
burning the other 900. `--abort-after 0` disables it.

## Targets

| Target | Country |
|---|---|
| `airbnb` | US |
| `allegro`| PL |
| `bol` | NL |
| `ebay` | US |
| `walmart_html` | US |
| `walmart_api` | US |
| `amazon_html` | US |
| `amazon_api`| US |
| `ubereats`| US |
| `emag`| RO |
| `brave` | US |
| `bing` | US |
| `workday` | US |
| `yahoo` | US |
| `google`| US |
| `duckduckgo`| US |
| `zillow` | US |
| `chatgpt` | US |
| `gemini`  | US |

