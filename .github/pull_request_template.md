## Summary

Describe the change and the problem it solves.

## Contract impact

- [ ] No evidence-ledger or validator change
- [ ] Backward-compatible ledger or validation change
- [ ] Breaking change documented and intentionally versioned

Explain any impact on causal rungs, evidence confidence, arrow status, rivals, provenance, or conclusion capping.

## Validation

- [ ] `python3 tools/validate_repository.py`
- [ ] `python3 -m unittest discover -s plugins/causal-reasoning/tests -p 'test_*.py' -v`
- [ ] Relevant manual research or prompt checks

## Trust and safety

Confirm that the change preserves calibrated language, disconfirming evidence, source independence, and authorization boundaries.
