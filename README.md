# VaultX

VaultX contains Python code for building search queries and opening investigative pivots.

The repository has two separate parts:

- `theosintvault/cli.py` classifies an input as an email, phone number, URL, username, or domain. The current CLI creates a Have I Been Pwned URL for an email address and a GitHub profile URL for a username. It does not run the separate pivot engine.
- `pivot_engine/` contains search and lookup functions. The current code queries DuckDuckGo and Bing, checks phone numbers against SpyDialer, removes duplicate results, and extracts domains from returned links.

The modules are not wired together as one complete investigation workflow. Review the code before using it in a case.

## Install

Python 3.8 or later.

```sh
git clone https://github.com/theosintvault/VaultX.git
cd VaultX
python -m pip install -e .
```

## Run the CLI

```sh
vaultx --help
vaultx analyst@example.com
vaultx sample_username
```

The CLI currently creates starting URLs for email addresses and usernames. Other input types are classified but do not produce lookup results.

## Tests

```sh
pytest
```
