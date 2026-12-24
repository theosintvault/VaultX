# Pivot engine

This directory contains the lookup code in `pivot.py` and the supporting modules under `api/`.

The current `run_pivot()` function accepts an email address, phone number, or other text. It searches DuckDuckGo and Bing, removes duplicate links, and extracts domains from the results. For phone numbers it also requests the SpyDialer page and checks the returned page text for a few line-type indicators.

The search and lookup functions use public websites. Results depend on those sites, their page markup, and their rate limits. The code catches request errors and may return an empty result.

The package CLI in `theosintvault/cli.py` does not call this module. Run and test the pivot code separately.
