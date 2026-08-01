# Evidence Grading and Identification

Use this reference before assigning a causal rung or confidence rating. Never collapse the two into one score.

## 1. Pearl's three causal rungs

| Rung | Question | Minimum requirement | Permitted wording |
|---|---|---|---|
| Association | How do X and Y vary together? | Descriptive or observational evidence | "X is associated with Y" |
| Intervention | What would happen to Y if X were set or changed? | Randomization or an explicit identification strategy with examined assumptions | "The identified estimate suggests changing X affects Y" |
| Counterfactual | What would have happened to this unit or event under a different X? | An explicit structural or potential-outcomes model plus unit/event evidence | "Under the stated model, this case would likely have differed if X had changed" |

Use `not-identified` when evidence establishes chronology, plausibility, correlation, or mechanism fragments but does not identify an intervention or counterfactual quantity.

Do not create extra "strong intervention" or "counterfactual-adjacent" Pearl levels. Describe strength through confidence and design details instead.

## 2. Evidence confidence

Grade confidence independently:

- **High**: design fits the claim; critical identifying assumptions are credible and tested where possible; measurements are valid; estimates are reasonably precise; provenance is independent; results are robust and transportable to the stated population.
- **Moderate**: design is relevant and assumptions are plausible, but one meaningful limitation remains in precision, robustness, independence, or transportability.
- **Low**: important assumptions are weak or untested, bias threats are material, measurement is indirect, estimates are unstable, or evidence comes from a narrow or dependent source base.
- **Very low**: anecdote, uncontrolled pre/post evidence, cross-sectional association with major unresolved alternatives, vendor assertion without inspectable support, or mechanism speculation.

Confidence is not a vote count. Several dependent studies can still yield low confidence; one strong randomized or quasi-experimental study may outweigh many weak correlations.

## 3. Evidence card for each arrow

Record:

| Field | Required content |
|---|---|
| Claim | Precise X → Y statement |
| Role | Load-bearing or supporting |
| Claim type | Causal, mechanistic, predictive, or historical attribution |
| Estimand | Exact effect or contrast, if quantitative |
| Population | Units and setting to which the claim applies |
| Time | Exposure, follow-up, and outcome windows |
| Design | RCT, DiD, RDD, IV, cohort, case study, mechanism test, etc. |
| Identification | Why the design distinguishes the effect from alternatives |
| Assumptions | Conditions required for identification |
| Effect | Estimate, unit, denominator, and uncertainty |
| Threats | Confounding, selection, measurement, reverse causality, interference, attrition |
| Provenance | Source IDs and shared-data cluster |
| Disconfirmation | Evidence or test that weakens the arrow |
| Judgment | Rung, confidence, and status |

## 4. Interpret common designs carefully

- **Randomized experiment**: supports intervention only if assignment, adherence, attrition, interference, and measurement are credible for the estimand.
- **Natural experiment**: supports intervention only when the source of variation and identifying assumptions are explicit and credible.
- **Difference-in-differences**: examine parallel trends, anticipation, compositional change, concurrent shocks, and treatment timing.
- **Regression discontinuity**: examine manipulation around the cutoff, continuity, bandwidth sensitivity, and local scope.
- **Instrumental variables**: examine relevance, exclusion, independence, monotonicity where needed, and the local nature of the estimand.
- **Synthetic control**: examine pre-treatment fit, donor contamination, placebo tests, and post-treatment shocks.
- **Longitudinal observational study**: establishes temporality but remains associational unless adjustment identifies the effect under defensible assumptions.
- **Cross-sectional correlation**: association only.
- **Uncontrolled pre/post comparison**: generally association only; history, trends, regression to the mean, and measurement change remain alternatives.
- **Mechanism demonstration**: strengthens plausibility and may identify a local component under intervention, but does not automatically identify the full real-world arrow.
- **Dose-response pattern**: strengthens coherence but may still reflect confounding or selection.
- **Case study or incident report**: useful for mechanism discovery and process tracing; weak for population-level effect size.

## 5. Cap the conclusion

The overall conclusion inherits the weakest required input:

- If any required load-bearing causal arrow is `hypothesis`, `contested`, `not-identified`, or association-only, state the causal conclusion as conditional or unresolved.
- If load-bearing arrows reach intervention with moderate or high confidence, make a causal statement only within the identified population, treatment contrast, and assumptions.
- Use counterfactual wording only when an explicit event- or unit-specific model supports it.
- Keep predictive accuracy, causal identification, and mechanistic plausibility as separate claims.

## 6. Source independence

Cluster sources that share an underlying dataset, press release, model, author group, or analysis. Count the cluster as one provenance line when assessing replication. Prefer diversity of design and data generation over superficial agreement.
