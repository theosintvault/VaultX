# VaultX

VaultX is a Python OSINT toolkit with separate query-generation and entity-pivot modules.

## Clone

```sh
git clone https://github.com/theosintvault/VaultX.git
cd VaultX
```

## Modules

- `dork_patterns/`: search query pattern utilities
- `pivot_engine/`: entity classification and pivot helpers
- `theosintvault/`: package and command-line entry point
- `cli/`: command-line implementation
- `tests/`: automated tests

## Development

Python 3.8 or later is declared in `pyproject.toml`. Install the project dependencies and run the test suite:

```sh
python -m pip install -e .
python -m pip install pytest
PYTHONPATH=. pytest
```

## Command line

The package entry point is configured in `pyproject.toml`. The CLI accepts one target value and prints the supported pivots for that input.

## Scope

The repository contains local query and pivot helpers. External lookups, live account checks, and complete coverage of every listed platform depend on the implementations and data files present in the repository.
