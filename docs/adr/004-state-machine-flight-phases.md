# 4. Flight Phase State Machine

- Status: Accepted
- Date: 2026-12-04

## Context

Deterministic SOP and FOQA evaluation depends on the aircraft's current flight
phase. No phase logic exists in the initial scaffold.

## Decision

Represent phase progression in a deterministic domain state machine driven by
normalized telemetry events. Keep transition thresholds and aviation
interpretations documented, reviewed, and testable independently of any
simulator adapter.

## Consequences

- State transitions can be replayed and tested with synthetic telemetry.
- Thresholds and hysteresis require authoritative, scope-appropriate
  documentation before implementation.
- Adapter details must not determine domain phase transitions.

## Alternatives considered

- Inferring phase independently inside each adapter was rejected because it
  would lead to inconsistent behavior across simulators.
- A phase derived from a single instantaneous sensor value was rejected as
  potentially unstable; transition logic should be explicit and testable.
