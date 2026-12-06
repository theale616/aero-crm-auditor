# Aero-CRM Auditor

[![CI](https://github.com/theale616/aero-crm-auditor/actions/workflows/ci.yml/badge.svg)](https://github.com/theale616/aero-crm-auditor/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-Apache--2.0-green.svg)](LICENSE)

Aero-CRM Auditor is an open-source engineering project for correlating flight
simulator telemetry (FDR) with crew voice events (CVR) to support flight-data,
CRM, and SOP review. Its core domain is simulator-agnostic; simulator protocols
are isolated in inbound adapters.

> **Important:** This project is an engineering aid for simulation and review.
> It is not an approved flight-deck tool, operational manual, or substitute for
> instructor guidance, manufacturer documentation, or operator-approved SOPs.
> No aviation rules are implemented in this initial scaffold.

## Project status

The repository is at the initial scaffolding stage. Package modules, domain
behavior, simulator integration, voice processing, and persistence are not yet
implemented.

## Architecture

```mermaid
flowchart LR
    Simulator["Flight simulator"]
    CrewAudio["Crew audio input"]
    Inbound["Inbound adapters<br/>UDP / audio VAD"]
    Application["Application services<br/>session correlation / audit orchestration"]
    Domain["Pure domain<br/>models / flight phases / SOP rules / ports"]
    Outbound["Outbound adapters<br/>STT / semantic audit / persistence"]
    STT["External STT API"]
    LLM["External audit API"]
    Store["SQLite / optional remote persistence"]
    Reviewer["Pilot / reviewer"]

    Simulator --> Inbound
    CrewAudio --> Inbound
    Inbound --> Application
    Application --> Domain
    Application --> Outbound
    Outbound --> STT
    Outbound --> LLM
    Outbound --> Store
    Application --> Reviewer
```

The telemetry receive path must remain non-blocking. External inference is
asynchronous and isolated from simulator polling; the domain layer has no
network or simulator dependencies.

### Container view

```mermaid
flowchart TB
    subgraph Local["Developer PC / simulator host"]
        Sim["X-Plane adapter<br/>UDP RREF"]
        Audio["Audio adapter<br/>VAD"]
        Core["Python application<br/>domain + use cases"]
        DB[("Local SQLite / JSON")]
        Sim --> Core
        Audio --> Core
        Core --> DB
    end
    Core -->|"async HTTPS; credentials via environment"| STT["External STT provider"]
    Core -->|"async HTTPS; credentials via environment"| Audit["External audit provider"]
```

External providers and free-tier terms may change. Provider use is optional and
must never block the local telemetry receive loop.

## Roadmap

1. **MVP:** X-Plane 11 UDP RREF adapter and Boeing 737-800 Zibo Mod mapping.
   Prefer standard X-Plane DataRefs when available; isolate aircraft-specific
   mappings in the adapter.
2. **Near-term:** X-Plane 12 support through adapter-level DataRef adjustments.
3. **Future:** MSFS 2020/2024 SimConnect adapter emitting the same domain
   telemetry contract.

Every simulator adapter must reliably release subscriptions when it shuts down.
All aircraft-specific procedures and deterministic rules require authoritative
documentation before implementation.

## Repository structure

```text
.
├── .github/
│   ├── copilot-instructions.md
│   ├── pull_request_template.md
│   └── workflows/ci.yml
├── docs/
│   ├── adr/
│   ├── architecture/
│   └── aviation-sops/
├── src/aero_crm/
│   ├── domain/
│   ├── application/
│   ├── adapters/inbound/
│   ├── adapters/outbound/
│   └── main.py
├── tests/
│   ├── unit/
│   └── integration/
├── .env.example
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
└── pyproject.toml
```

See [docs/architecture/system-context-c4.md](docs/architecture/system-context-c4.md)
and [docs/architecture/sequence-diagrams.md](docs/architecture/sequence-diagrams.md)
for architecture details. Decisions are recorded in [docs/adr/](docs/adr/).

## Development

Requires Python 3.10 or newer:

```shell
python -m venv .venv
# Activate the virtual environment for your shell.
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
ruff check .
ruff format --check .
mypy
pytest
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for branch, commit, and review guidance.
