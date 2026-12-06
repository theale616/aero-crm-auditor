# 3. X-Plane UDP RREF Protocol

- Status: Accepted
- Date: 2026-12-04

## Context

The first simulator integration targets X-Plane 11 and the Boeing 737-800
Zibo Mod. Simulator telemetry must be translated into a simulator-neutral
domain representation.

## Decision

Implement an inbound X-Plane UDP adapter using RREF subscriptions. Prefer
standard X-Plane DataRefs when available and isolate aircraft-specific Zibo
DataRefs in a mapping owned by the adapter. Always unsubscribe all active
references with frequency zero during adapter shutdown.

## Consequences

- UDP parsing and simulator-specific names stay outside domain logic.
- X-Plane 12 may reuse the adapter with a revised mapping.
- Protocol decoding and resource cleanup require integration tests with
  synthetic datagrams and mocked transport; no live simulator is needed for
  unit tests.

## Alternatives considered

- Embedding X-Plane DataRef names in domain rules was rejected because it would
  make the domain simulator-dependent.
- Polling over synchronous HTTP was rejected because the simulator interface
  is UDP and the telemetry loop must remain non-blocking.
