# Sweep #25732 — Solving large quadratic assignment problems with extended doubly nonnegative bounds (`arXiv:2612.09816`, Cycle #2831)

- **Date:** 2026-12-10
- **Paper:** *Solving large quadratic assignment problems with extended doubly nonnegative bounds*, `arXiv:2612.09816` (`Combinatorial Optimization & Parallel B&B, QAP cognac/candor Solver (math.OC)`)
- **Contribution:** [#23221 — `contributions/2026-12-10_cognac_qap_branch_and_bound/NOTE.md`](../contributions/2026-12-10_cognac_qap_branch_and_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25637` | **Verifier SHA-256:** `c8f723b25ae43dda1b1ebb14f872e627eebcd05aec2cb65e9c42a3045a02df9f`
- **Verification:** **CLEAN PASS** — `python -W error verify_cognac_qap_bnb.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CognacQAPBnB.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering dual warm-start quadratic form preservation, give-up & cut-zone pruning rules, QPB valid inequalities, and candor utilization
- Formalized 20 Init-only Lean 4.36.0 theorems including warm_start_quadratic_form_exact, giveup_bound_below_tau_implies_prune, and cut_zone_floor_at_one (ALL_ZERO_BAD)
