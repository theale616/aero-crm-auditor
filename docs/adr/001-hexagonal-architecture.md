# 1. Hexagonal Architecture

- Status: Accepted
- Date: 2026-12-04

## Context

The auditor must support multiple simulators while keeping aviation-domain
behavior independent of simulator protocols, networks, and persistence.

## Decision

Organize the system into a pure domain, application use cases, and inbound and
outbound adapters. Define boundaries through domain ports and inject adapters
into application services.

## Consequences

- Domain behavior can be unit tested with synthetic data and no simulator.
- Simulator-specific decoding stays in inbound adapters.
- Additional ports and adapters are required when introducing new providers or
  persistence mechanisms.

## Alternatives considered

- Simulator-specific business logic was rejected because it couples rules to a
  single telemetry protocol.
- A layered design with infrastructure dependencies in the domain was rejected
  because it makes isolated testing and simulator portability harder.
