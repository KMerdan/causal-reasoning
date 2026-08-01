# Contributing

Thanks for helping improve Causal Reasoning. Contributions should make causal analysis more rigorous, auditable, or usable without overstating what an evidence design identifies.

## Before opening a pull request

1. Open an issue for substantial workflow, ledger, or grading changes.
2. Fork the repository and create a focused branch.
3. Keep agent judgment and research guidance in `SKILL.md` or `references/`; keep deterministic ledger checks in Python.
4. Add tests for validator or serialized-contract changes.
5. Run the complete check suite.

```bash
make check
```

## Design invariants

- Causal rung, evidence confidence, and arrow status remain separate judgments.
- Association is never promoted to intervention without an explicit identification argument.
- Every substantive analysis represents at least one credible rival model.
- Disconfirming evidence and failed hypotheses remain visible.
- Source independence is assessed by underlying provenance, not citation count.
- The conclusion is capped by the weakest required load-bearing arrow.
- Visual polish never implies more certainty than the ledger supports.

## Skill changes

Keep `SKILL.md` concise and imperative. Put extended frameworks, domain-specific checks, and output guidance in `references/`; reusable output material in `assets/`; deterministic validation in `scripts/`. The skill folder must keep matching frontmatter and `agents/openai.yaml` metadata.

## Pull requests

Explain:

- the problem and intended behavior;
- why the change preserves the causal invariants;
- evidence-ledger or compatibility impact;
- tests and manual checks performed.

Do not commit credentials, private research data, copyrighted source corpora, generated evidence ledgers, caches, or unrelated formatting churn.

By contributing, you agree that your contribution is licensed under the MIT License.
