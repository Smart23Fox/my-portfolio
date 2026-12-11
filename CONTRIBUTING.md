# Development Guide

## Setup

```bash
python -m venv .venv
# Activate the environment, then:
python -m pip install -e ".[dev]"
```

## Quality checks

Run the test suite with:

```bash
pytest
```

Keep functions focused, add tests for behavior changes, use type hints where helpful, and document non-obvious decisions.
