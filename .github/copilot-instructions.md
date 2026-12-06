# Aero-CRM Auditor Engineering Directives

## Mission and boundaries

Aero-CRM Auditor is a simulator-agnostic flight-data monitoring (FDM/FOQA)
and cockpit resource management (CRM)/standard operating procedure (SOP)
auditing platform for PC flight simulators. It correlates timestamped flight
telemetry (FDR) with crew voice events (CVR). It is an engineering aid, not a
replacement for approved operational manuals, training, or flight-deck
judgment.

Keep aviation rules in the pure domain layer. Simulator protocols, audio
capture, external inference, and persistence belong in adapters behind
application/domain ports.

## Runtime and cost constraints

- Support Python 3.10 and newer, with complete type annotations and Google- or
  NumPy-style docstrings for implemented public behavior.
- The target developer machine has integrated graphics and limited CPU/RAM.
  Do not add local heavyweight AI inference or GPU frameworks (including
  PyTorch, TensorFlow, local Whisper, or local LLMs).
- Speech recognition and semantic reasoning must use asynchronous HTTP APIs.
  Treat free-tier availability and quotas as provider-controlled; never imply
  a permanent zero-cost guarantee.
- Keep simulator telemetry reception non-blocking. Isolate HTTP work from the
  UDP receive loop with asyncio or a thread-safe queue.
- Never store secrets in source control. `.env.example` contains placeholders
  only; actual `.env` files and raw audio are local data.

## Architecture

- `domain/`: simulator-, network-, and I/O-independent models, state machines,
  rules, and ports.
- `application/`: use cases, orchestration, and time-window correlation.
- `adapters/inbound/`: simulator protocols and audio input.
- `adapters/outbound/`: external inference and persistence.
- Keep simulator-specific DataRefs and protocol details inside their inbound
  adapter; prefer standard X-Plane DataRefs where suitable and isolate Zibo
  mappings.
- Subscription resources must be closed reliably, including UDP `freq=0`
  unsubscribe messages on adapter shutdown.
- New architectural decisions require a MADR-format ADR under `docs/adr/`.
- Every implemented aviation rule needs a corresponding explanation and
  authoritative reference in `docs/aviation-sops/`. Do not invent aircraft
  procedures or present simulator behavior as approved operational guidance.

## Quality and verification

- Use Ruff for linting/formatting, Mypy for static typing, and Pytest for tests.
- Unit tests must exercise the domain with synthetic data; they must never
  require a simulator, microphone, network, or provider credentials.
- Add focused tests for behavior introduced or corrected.
- Update directly related documentation and `CHANGELOG.md` for user-visible
  changes.
- Preserve existing conventions, report errors explicitly, and avoid broad
  exception handling or silent fallbacks.

## Git and review

- Use GitHub Flow: branch from `main`, keep `main` stable, and submit changes
  through a pull request.
- Use Conventional Commits: `type(scope): imperative description` in English.
- Before review, run relevant Ruff, Mypy, and Pytest checks, update docs and the
  changelog where applicable, and complete `.github/pull_request_template.md`.
