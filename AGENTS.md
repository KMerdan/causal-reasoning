# Repository guidance

The installable plugin lives in `plugins/causal-reasoning/`. Keep causal judgment in the skill instructions and deterministic evidence-ledger validation in Python.

Before submitting a change:

1. Preserve the separation between causal rung, evidence confidence, and arrow status.
2. Never introduce language that upgrades association to intervention without an identification strategy.
3. Keep credible rivals, disconfirming evidence, source provenance, and the weakest-link conclusion cap visible.
4. Update tests whenever ledger fields, allowed values, warnings, or validation behavior change.
5. Run `python3 tools/validate_repository.py` and the full unit test suite.

Do not commit credentials, private source material, completed user ledgers, generated reports, Python caches, or personal research data.
