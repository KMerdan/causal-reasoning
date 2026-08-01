# Quantitative Validation Patterns

Use these checks when a number materially influences the conclusion. Distinguish validation of a descriptive number, a forecast, and a causal effect.

## 1. Define the quantity

Record:

- construct and operational definition;
- numerator, denominator, unit, currency, and price basis;
- population, geography, and inclusion criteria;
- measurement and follow-up period;
- point estimate, interval, and missing-data treatment;
- for causal effects, the estimand and comparison condition.

Do not compare numbers until definitions align.

## 2. Trace provenance and dependence

Identify the original data generator and method. Cluster reports that reuse the same dataset, model, press release, forecast, or analyst estimate. Agreement among dependent sources is not replication.

Prefer independent data generation, methods, and institutions. Record conflicts instead of averaging incompatible estimates.

## 3. Reconstruct where possible

Rebuild a headline number from observable components:

`total = eligible population × exposure/adoption × unit amount`

For each component, state its source, definition, assumption, and uncertainty. Compare the reconstructed value with the headline estimate only after aligning scope.

## 4. Check arithmetic and time structure

- Recalculate percentages, rates, denominators, growth, and compounding.
- Distinguish nominal from real values and stock from flow.
- Check base year, calendar versus fiscal periods, revisions, and missing intervals.
- For time series, inspect structural breaks, changing definitions, seasonality, and autocorrelation.

Arithmetic consistency is necessary, not evidence of causal validity.

## 5. Examine uncertainty and sensitivity

Prefer reported standard errors, confidence or credible intervals, and design-based uncertainty. When unavailable, expose a defensible range rather than invent precision.

Vary the assumptions most capable of changing the decision. Report threshold values: how wrong would an input need to be before the conclusion changes? Avoid arbitrary pessimistic/base/optimistic labels without justified ranges.

## 6. Validate causal estimates with design diagnostics

Use diagnostics matched to the design:

- randomization and sample-ratio checks;
- pre-trends and event studies for difference-in-differences;
- balance, overlap, and sensitivity to adjustment choices;
- manipulation and bandwidth checks for regression discontinuity;
- first-stage strength and exclusion concerns for instruments;
- donor fit and placebo tests for synthetic controls;
- negative controls, falsification outcomes, or placebo interventions;
- robustness to alternative specifications and missing-data assumptions.

A second calculation from the same design is not independent validation.

## 7. Check transportability

Compare the study and target populations on treatment version, baseline risk, institutional setting, geography, time, and effect modifiers. State when an estimate is local and should not be generalized.

## 8. Treat predictive indicators honestly

Funding, job postings, downloads, stars, patents, announcements, and search interest can test a forecast's predictive plausibility. They do not establish that manipulating the indicator would cause the forecasted outcome.

Label leading indicators as predictive and check whether the relationship held out of sample.

## Reporting rule

Do not use fixed source-count or percentage-convergence thresholds as a universal confidence score. Base confidence on design fit, independence, measurement, uncertainty, robustness, and applicability to the target decision.
