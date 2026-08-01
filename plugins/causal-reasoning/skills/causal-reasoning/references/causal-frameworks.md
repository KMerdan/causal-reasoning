# Causal Frameworks

Read this reference when the causal model needs more depth than the core workflow provides.

## Pearl's structural causal hierarchy

Keep the three rungs distinct:

1. **Association**: `P(Y | X)` answers what is observed when X is present.
2. **Intervention**: `P(Y | do(X))` answers what would happen if X were set. Identification requires randomization or a valid strategy such as an admissible adjustment set, front-door criterion, instrumental variable, regression discontinuity, or other defensible quasi-experiment.
3. **Counterfactual**: `P(Y_x | evidence)` answers what would have happened to a particular unit or event under an unrealized X. This requires a structural or potential-outcomes model plus assumptions linking observed and unobserved worlds.

Do not add a fourth Pearl rung. Describe evidence strength separately from the rung.

## DAG anatomy

- **Mediator**: `X → M → Y`. M transmits part of X's effect. Conditioning on M changes the estimand and can block part of the total effect.
- **Confounder**: `X ← C → Y`. C opens a back-door path that can create a non-causal association.
- **Collider**: `X → C ← Y`. Conditioning on C can create a spurious association.
- **Selection node**: conditioning on inclusion or observation can distort the population relationship.
- **Feedback**: time-index variables when cycles exist; ordinary DAGs cannot contain a same-time directed cycle.

Before choosing controls, decide whether the target is total, direct, mediated, or policy-relevant effect. Do not control automatically for every observed variable.

## Counterfactual reasoning

Ask whether the outcome would differ in the nearest relevant world where the candidate cause changes and other structural conditions remain appropriately fixed.

Watch for:

- **overdetermination**: multiple sufficient causes;
- **pre-emption**: a backup cause would have fired;
- **consistency**: the observed outcome under the observed treatment matches the corresponding potential outcome;
- **positivity**: relevant treatment alternatives exist for comparable units;
- **model dependence**: event-specific counterfactuals may rest heavily on untestable structural assumptions.

## Mechanistic and manipulationist reasoning

Describe what transmits the effect and what intervention would change it. Mechanism evidence improves explanatory credibility and helps rule out alternatives, but it does not automatically identify the population-level causal effect.

For every mechanism, ask:

- Is each intermediate observed, intervened on, or merely posited?
- Does changing the intermediate change the downstream outcome?
- Could the same trace arise from a rival mechanism?
- Does the mechanism operate in the target population and time window?

## INUS conditions

Many causes are an insufficient but necessary part of an unnecessary but sufficient combination. Use this lens for incidents, historical events, and complex organizations.

Report whether a factor is:

- necessary;
- sufficient;
- contributing;
- enabling;
- a trigger;
- part of a conjunction with other conditions.

Avoid the single-cause fallacy when several conditions combine.

## Granger causality and prediction

Granger causality means past X improves prediction of Y beyond past Y and included covariates. It is a predictive temporal result, not sufficient proof that manipulating X changes Y. Label it predictive unless a separate identification argument supports intervention.

## Model comparison

Compare rival models by the evidence traces they predict, not by narrative elegance. Prefer the model that:

- explains the observed chronology and mechanism;
- survives relevant falsification attempts;
- relies on fewer unsupported load-bearing arrows;
- makes discriminating predictions that hold;
- fits the target decision and population.

Allow models to merge when causes are conjunctural or operate through distinct pathways.
