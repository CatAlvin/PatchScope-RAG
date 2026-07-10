# Contributing

This is initially a single-student research project, but it follows a lightweight professional workflow.

## Development setup

```bash
python -m venv .venv
python -m pip install -e ".[dev]"
python -m pytest
python -m ruff check .
```

## Before a pull request

- keep secrets and downloaded datasets out of Git;
- add or update tests for changed behavior;
- run `python -m pytest`;
- run `python -m ruff check .`;
- describe the experiment or behavior change;
- do not include unverified performance claims.

## Branch names

```text
feat/github-client
feat/ast-chunker
experiment/graph-one-hop
fix/base-commit-validation
```

## Commit messages

Use a short prefix such as `feat:`, `fix:`, `test:`, `docs:`, `chore:` or `experiment:`.
