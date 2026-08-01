# Domain Adapters

Select only the adapter matching the claim. Do not apply one domain's checklist mechanically to another.

## Policy, economics, and social systems

Prefer a DAG plus an explicit estimand. Look for randomized rollout, difference-in-differences, regression discontinuity, instrumental variables, synthetic controls, panel designs, or a defensible adjustment set.

Check:

- policy timing, anticipation, spillovers, and concurrent shocks;
- treatment assignment and comparison-group construction;
- parallel trends or other design-specific assumptions;
- heterogeneous effects and local versus population-wide estimands;
- equilibrium responses and interference between units;
- external validity across jurisdictions and time.

Do not treat a policy change followed by an outcome change as causal without a credible counterfactual comparison.

## Biomedical and epidemiological claims

Prefer randomized trials for interventions and well-designed cohort, case-control, or quasi-experimental evidence when trials are unavailable or inappropriate.

Check:

- outcome definition, diagnostic criteria, exposure measurement, and follow-up;
- randomization, adherence, attrition, blinding, and harms;
- confounding by indication, healthy-user effects, immortal-time bias, and selection;
- absolute as well as relative effects and uncertainty;
- population, dose, duration, baseline risk, and transportability.

Use `bradford-hill.md` only as a supporting observational checklist. It never replaces identification.

## Engineering incidents and operational root cause

Use a fault tree, event timeline, change analysis, and reproducible tests. Treat 5 Whys as hypothesis generation, not proof.

Check:

- whether the proposed failure mode is physically or logically capable of producing the symptom;
- logs, traces, telemetry, configuration, environment, and sequence of events;
- recent changes and controls that should have prevented or detected the failure;
- reproduction under intervention and disappearance when the cause is removed;
- common-cause failures, latent conditions, human factors, and organizational controls;
- alternative failure paths and evidence that discriminates among them.

Separate trigger, contributing conditions, failed safeguards, and systemic causes. Do not stop at the nearest human action.

## Product experiments and digital systems

Prefer randomized experiments or credible phased rollouts.

Check:

- assignment integrity and sample-ratio mismatch;
- instrumentation changes and metric validity;
- attrition, novelty, learning, and seasonality;
- interference, network effects, and contamination;
- multiple testing and pre-specified outcomes;
- practical significance, heterogeneous effects, and guardrail metrics.

Do not infer long-run effects from a short experiment without an explicit persistence argument.

## Historical and one-off event attribution

Use chronology, process tracing, counterfactual comparison, and INUS reasoning. Seek documentary evidence that the proposed cause was present, preceded the outcome, activated a mechanism, and mattered relative to credible alternatives.

Check:

- nearest plausible worlds in which the cause is absent;
- overdetermination, pre-emption, and conjunctural causation;
- whether the cause was necessary, sufficient, contributing, or enabling;
- whether evidence was recorded before the outcome or reconstructed afterward;
- whether the rival explanation predicts distinct traces that are absent or present.

Avoid false numerical precision for unique events. Report bounded attribution and model dependence.

## Business, markets, and technology trends

Separate:

1. current-state facts;
2. causal drivers;
3. predictive indicators;
4. strategic implications.

Check reverse causality, survivor and selection bias, vendor incentives, shared forecast data, category-definition drift, and macroeconomic common causes. Treat funding, job postings, downloads, stars, patents, and announcements as predictive proxies unless a design identifies their effect.

Use recent sources for current conditions but retain older high-quality causal studies for stable mechanisms. A forecast can be useful without being causal; label it accordingly.
