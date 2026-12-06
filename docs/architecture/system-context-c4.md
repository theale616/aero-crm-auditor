# System Context and Container Architecture

These diagrams describe the intended boundaries. The initial repository
scaffold does not yet implement the depicted runtime behavior.

## Context

```mermaid
 C4Context
    title System Context - Aero-CRM Auditor
    Person(pilot, "Pilot / Reviewer", "Reviews simulator flight telemetry and audit findings")
    System(auditor, "Aero-CRM Auditor", "Correlates flight telemetry and crew voice events")
    System_Ext(sim, "Flight Simulator", "Provides simulator telemetry")
    System_Ext(stt, "External STT API", "Transcribes submitted audio segments")
    System_Ext(llm, "External Audit API", "Assists with semantic CRM review")
    Rel(pilot, auditor, "Configures and reviews")
    Rel(sim, auditor, "Telemetry over simulator adapter")
    Rel(auditor, stt, "Asynchronous HTTPS")
    Rel(auditor, llm, "Asynchronous HTTPS")
```

## Containers

```mermaid
 C4Container
    title Container View - Aero-CRM Auditor
    Person(reviewer, "Pilot / Reviewer")
    System_Boundary(system, "Aero-CRM Auditor") {
        Container(adapters, "Inbound adapters", "Python", "Receive simulator telemetry and voice input")
        Container(app, "Application services", "Python", "Coordinate sessions and audits")
        Container(domain, "Domain", "Python", "Pure models, policies, and ports")
        Container(outbound, "Outbound adapters", "Python", "External inference and persistence")
        ContainerDb(db, "Local store", "SQLite / JSON", "Optional local flight records")
    }
    System_Ext(sim, "Flight Simulator")
    System_Ext(apis, "External inference APIs")
    Rel(sim, adapters, "Telemetry")
    Rel(adapters, app, "Normalized events")
    Rel(app, domain, "Uses")
    Rel(app, outbound, "Uses ports")
    Rel(outbound, apis, "Asynchronous HTTPS")
    Rel(outbound, db, "Persistence")
    Rel(reviewer, app, "Reviews findings")
```

## Components

```mermaid
flowchart LR
    Transport["Simulator transport adapter"] --> Mapper["Simulator-specific DataRef mapper"]
    Mapper --> Normalizer["Telemetry normalization"]
    Audio["Voice input adapter"] --> Session["Flight session use case"]
    Normalizer --> Session
    Session --> Rules["Deterministic domain rules"]
    Session --> Auditor["Audit orchestration"]
    Rules --> Findings["Domain findings"]
    Auditor --> Findings
    Auditor --> STT["STT port"]
    Auditor --> Semantic["Semantic audit port"]
    Auditor --> Repository["FDR repository port"]
```
