# Sequence Diagrams

The diagrams describe intended flows, not implemented behavior.

## Simulator UDP telemetry

```mermaid
sequenceDiagram
    participant App as Application
    participant Adapter as X-Plane UDP adapter
    participant Sim as X-Plane
    App->>Adapter: Start telemetry session
    Adapter->>Sim: Subscribe to RREF DataRefs
    loop Telemetry polling
        Sim-->>Adapter: UDP telemetry datagram
        Adapter->>Adapter: Decode and normalize frame
        Adapter-->>App: Publish TelemetryFrame without waiting on HTTP
    end
    App->>Adapter: Close session
    Adapter->>Sim: Unsubscribe (frequency 0)
```

## Voice activity and transcription

```mermaid
sequenceDiagram
    participant Mic as Audio input
    participant VAD as Audio VAD adapter
    participant Queue as Bounded work queue
    participant STT as External STT API
    participant App as Application
    Mic->>VAD: Audio samples
    VAD->>VAD: Detect speech segment
    VAD->>Queue: Enqueue bounded audio segment
    Queue-->>STT: Asynchronous HTTPS request
    STT-->>App: Transcript with timestamps
    App->>App: Correlate with telemetry window
```

## Audit orchestration

```mermaid
sequenceDiagram
    participant App as Audit service
    participant Domain as Deterministic rules
    participant API as External semantic audit API
    participant Repo as FDR repository
    App->>Domain: Evaluate synthetic/domain events
    Domain-->>App: Deterministic findings
    App->>API: Send eligible context asynchronously
    API-->>App: Structured semantic findings
    App->>Repo: Persist findings and correlated records
```
