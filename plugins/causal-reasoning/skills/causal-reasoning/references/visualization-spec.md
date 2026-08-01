# Causal Visualization

Use a diagram only when it makes the model easier to understand than an arrow list or evidence table. Stabilize the model first; do not redraw Mermaid after every search batch.

## Mermaid DAG

Use left-to-right flow for causal paths. Give every edge an arrow ID that maps to the evidence ledger. Keep grades in a nearby table instead of cramming full citations onto the graph.

```mermaid
flowchart LR
    classDef exposure fill:#fde68a,stroke:#92400e,stroke-width:2px
    classDef mediator fill:#bfdbfe,stroke:#1e3a8a
    classDef outcome fill:#bbf7d0,stroke:#14532d,stroke-width:2px
    classDef threat fill:#fee2e2,stroke:#991b1b,stroke-dasharray:5 5

    X[Exposure]:::exposure
    M(Mediator):::mediator
    Y([Outcome]):::outcome
    C[/Potential confounder/]:::threat

    X -->|A1: proposed mechanism| M
    M -->|A2: downstream effect| Y
    C -.->|A3: rival path| X
    C -.->|A4: rival path| Y
```

## Semantics

- Use solid edges for supported causal arrows with an explicit identification argument.
- Use dashed edges for hypotheses, contested arrows, associations, and rival paths.
- Label prediction or correlation explicitly; do not let line style imply a causal rung that the ledger does not support.
- Show confounders, selection, feedback, and intervention points only when relevant to the question.
- Time-index variables when feedback would otherwise create a cycle.

## Readability

- Prefer 12 or fewer nodes in the main diagram.
- Split a large model into a high-level DAG and focused sub-DAGs.
- Use short node names and edge mechanisms.
- Pair the diagram with an evidence table containing arrow ID, rung, confidence, status, and sources.
- Ensure the diagram and ledger use identical arrow IDs.

## Codex rendering

Embed Mermaid directly in Markdown when supported. If the user requests an interactive explanation, chart, or simulator, use the installed visualization skill. If a document format needs a rasterized diagram, use the relevant document or presentation workflow and visually verify the result.
