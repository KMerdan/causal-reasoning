# Bradford Hill — Conditional Observational Checklist

Use this reference only for biomedical, epidemiological, environmental-health, or closely analogous observational claims. Do not use it as a universal causal score and do not count satisfied considerations to "prove" causation.

Bradford Hill can strengthen or weaken an observational interpretation. It does not replace a DAG, an estimand, or an identification strategy.

## Considerations

1. **Temporality**: Did the exposure precede the outcome? This is necessary but not sufficient.
2. **Strength**: How large is the association, and how strong would an omitted cause need to be to explain it?
3. **Consistency**: Does the pattern replicate across independent populations, designs, teams, and data-generating processes?
4. **Dose-response**: Does changing exposure correspond to changing outcome, and could the gradient reflect confounding, selection, or measurement?
5. **Experiment**: Does randomized or credible quasi-experimental evidence support the direction?
6. **Plausibility**: Is a mechanism compatible with established science?
7. **Coherence**: Does the interpretation fit the wider evidence without selective omission?
8. **Specificity**: Is the link specific enough to discriminate alternatives? Treat this as weak because most causes and outcomes are multi-factorial.
9. **Analogy**: Do genuinely comparable exposures produce comparable outcomes? Treat analogy as hypothesis support, not identification.

## Apply without overclaiming

For each relevant consideration, record:

- satisfied, mixed, not satisfied, or not applicable;
- source IDs;
- the strongest alternative explanation;
- whether the result affects confidence or the causal rung.

Most Bradford Hill results affect **confidence only**. Promote an arrow from association to intervention only when the underlying design identifies `P(Y | do(X))` under explicit, credible assumptions.

## Compact reporting example

| Consideration | Result | Sources | Interpretation |
|---|---|---|---|
| Temporality | Satisfied | S1, S3 | Exposure precedes outcome; reverse timing less likely |
| Dose-response | Mixed | S2 | Gradient exists but residual confounding remains plausible |
| Experiment | Not satisfied | — | No identified intervention evidence |
| Plausibility | Satisfied | S4 | Mechanism supported; confidence improves, rung unchanged |
