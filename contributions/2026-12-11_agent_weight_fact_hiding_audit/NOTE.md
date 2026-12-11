# Coding Agents Can Hide and Restore Facts in Model Weights (`arXiv:2612.15395`)

- **Cycle:** `#3443` | **Contrib:** `#27198` | **Sweep:** `#30349`
- **Opportunity ID:** `OPP-2026-12-11-30254`
- **Domain:** `Artificial Intelligence (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_agent_weight_fact_hiding_audit.py`](./verify_agent_weight_fact_hiding_audit.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fba4e102d77889aca1ad6c8942055703e87646954a3ba30c12bbfc90ac533215`
- **Lean 4.36.0 Module:** [`AgentWeightFactHidingAudit.lean`](./AgentWeightFactHidingAudit.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies weight-editing audit table (10/100 hidden facts, 10/13 restored with 3 misses on embedding edits, 0/18 restored under true removal yet 13/18 retain 3-8 nats/token), zero-gradient linear cipher weight restoration (w + d) - d = w, and e^3 > 19x log-prob excess.

- Verified 3 exact-Q weight-audit suites confirming 10/13 vs 0/18 recovery splits, zero-error cipher unmasking, and >19x probability elevation at 3 nats/token
- Formalized 20 Init-only Lean 4.36.0 theorems including weight_cipher_exact_restore, exp_lower_bound_cube_above_19, and audit_failure_not_removal (ALL_ZERO_BAD)
