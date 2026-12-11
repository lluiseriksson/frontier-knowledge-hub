# Sweep #30349 — Coding Agents Can Hide and Restore Facts in Model Weights (`arXiv:2612.15395`, Cycle #3443)

- **Date:** 2026-12-11
- **Paper:** *Coding Agents Can Hide and Restore Facts in Model Weights*, `arXiv:2612.15395` (`Artificial Intelligence (cs.AI)`)
- **Contribution:** [#27198 — `contributions/2026-12-11_agent_weight_fact_hiding_audit/NOTE.md`](../contributions/2026-12-11_agent_weight_fact_hiding_audit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30254` | **Verifier SHA-256:** `fba4e102d77889aca1ad6c8942055703e87646954a3ba30c12bbfc90ac533215`
- **Verification:** **CLEAN PASS** — `python -W error verify_agent_weight_fact_hiding_audit.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AgentWeightFactHidingAudit.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q weight-audit suites confirming 10/13 vs 0/18 recovery splits, zero-error cipher unmasking, and >19x probability elevation at 3 nats/token
- Formalized 20 Init-only Lean 4.36.0 theorems including weight_cipher_exact_restore, exp_lower_bound_cube_above_19, and audit_failure_not_removal (ALL_ZERO_BAD)
