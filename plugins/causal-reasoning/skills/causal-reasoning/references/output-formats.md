# Output Formats

Default to a concise inline Markdown answer in the user's language. Ask about format only when the requested audience or artifact materially changes the work.

## Rapid answer

Use:

1. **Answer**: one calibrated sentence.
2. **Mechanism**: the minimal supported path.
3. **Strongest evidence**: design and result, not just source count.
4. **Best rival**: why it is weaker, merged, or unresolved.
5. **Confidence and limit**: weakest load-bearing arrow.
6. **What would change the answer**: one or two discriminating observations.

## Standard report

```markdown
# [Causal question]

## Conclusion
[Calibrated answer, scope, and confidence.]

## Causal model
[Minimal DAG or arrow list.]

## Load-bearing evidence
| Arrow | Role | Design / identification | Effect | Causal rung | Confidence | Status | Sources |
|---|---|---|---|---|---|---|---|

## Rival explanations
[Best alternatives, predicted traces, and adjudication.]

## Quantitative checks
[Definitions, provenance, uncertainty, and sensitivity only when material.]

## Trust audit
[Binding weakness, assumptions, bias threats, source dependence, and unchecked claims.]

## What would change the conclusion
[Specific next evidence.]

## Sources
[Numbered primary links with date and contribution.]
```

## Deep report

Add:

- precise estimands and populations;
- full per-arrow evidence cards;
- identification assumptions and diagnostics;
- source-provenance clusters;
- sensitivity and transportability analysis;
- rival-model comparison;
- completed evidence ledger as a companion artifact.

Keep the executive summary short; place methodology and the full audit in later sections or appendices.

## Artifact routing

- For Word documents, presentations, PDFs, spreadsheets, interactive visuals, or websites, use the corresponding installed artifact skill and follow its render-and-verify workflow.
- Save user-facing artifacts to the current workspace's designated output folder.
- Link local artifacts with clickable Markdown paths supported by Codex. Never use `computer://` links.
- Do not create an artifact when inline Markdown answers the request better.

## Calibrated language

| Evidence state | Prefer |
|---|---|
| Association only | "X is associated with Y" |
| Plausible mechanism, no identification | "This mechanism is consistent with the evidence but not identified" |
| Identified intervention, material assumptions | "The identified estimate suggests an effect under these assumptions" |
| Strong identified evidence | "The evidence supports an effect in the studied population" |
| Load-bearing uncertainty | "The causal conclusion remains unresolved" |
| Synthesis | "Taken together, these findings imply..." and label it as synthesis |

Avoid "the data proves" and do not use confident tone to compensate for weak identification.
