# 2. Cloud Inference and No Local GPU

- Status: Accepted
- Date: 2026-12-04

## Context

The target developer machine has integrated graphics and constrained local
resources. Speech recognition and semantic language analysis must not degrade
simulator performance.

## Decision

Do not add heavyweight local inference frameworks or models. Delegate optional
speech recognition and semantic analysis to external APIs through asynchronous
HTTP adapters. Keep secrets in environment configuration and isolate all
provider work from telemetry reception.

## Consequences

- Local CPU and memory requirements remain modest.
- Provider availability, network connectivity, privacy, quotas, and pricing are
  external constraints that must be surfaced and documented.
- Free tiers are subject to provider terms and may change; the application must
  handle unavailable inference without blocking telemetry.

## Alternatives considered

- Local GPU/CPU model inference was rejected due to the hardware and resource
  constraints.
- Synchronous provider calls in the telemetry loop were rejected because they
  could block data collection.
