# Contributing

Thank you for helping improve Aero-CRM Auditor. Contributions should preserve
the simulator-agnostic domain and the project's low-resource, API-based
inference constraints.

## Development setup

Use Python 3.10 or newer. From the repository root:

```shell
python -m venv .venv
# Activate the virtual environment for your shell.
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Copy `.env.example` to `.env` only if a feature needs provider credentials.
Never commit `.env`, secrets, raw audio, or local flight databases. Unit tests
must not require credentials, network access, audio hardware, or an open
simulator.

## Branches and commits

Create a short-lived branch from `main`, using a descriptive prefix such as
`feat/`, `fix/`, `docs/`, `refactor/`, `test/`, or `chore/`.

Use Conventional Commits with an imperative English description:

```text
feat(telemetry): parse X-Plane RREF datagrams
```

Open a pull request against `main` and complete
`.github/pull_request_template.md`.

## Quality checks

Run these checks before opening a pull request:

```shell
ruff check .
ruff format --check .
mypy
pytest
```

Add focused synthetic-data tests for behavior changes. Update the relevant
architecture or aviation documentation and `CHANGELOG.md` when appropriate.
Any implemented aviation rule must cite authoritative material in
`docs/aviation-sops/`; do not infer operational guidance from simulator defaults.
