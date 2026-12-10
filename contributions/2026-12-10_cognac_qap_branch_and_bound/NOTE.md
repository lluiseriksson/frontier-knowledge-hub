# Solving large quadratic assignment problems with extended doubly nonnegative bounds (`arXiv:2612.09816`)

- **Cycle:** `#2831` | **Contrib:** `#23221` | **Sweep:** `#25732`
- **Opportunity ID:** `OPP-2026-12-10-25637`
- **Domain:** `Combinatorial Optimization & Parallel B&B, QAP cognac/candor Solver (math.OC)`
- **Python Verifier (`-W error`):** [`verify_cognac_qap_bnb.py`](./verify_cognac_qap_bnb.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c8f723b25ae43dda1b1ebb14f872e627eebcd05aec2cb65e9c42a3045a02df9f`
- **Lean 4.36.0 Module:** [`CognacQAPBnB.lean`](./CognacQAPBnB.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies child dual warm-start quadratic invariance Z^c_{00}=11, Z^c_{0a}=2, denominator-cleared give-up pruning 197/2 < 100, cut-zone floor >= zeta, and candor efficiency 475/512.

- Verified 3 exact-Q suites covering dual warm-start quadratic form preservation, give-up & cut-zone pruning rules, QPB valid inequalities, and candor utilization
- Formalized 20 Init-only Lean 4.36.0 theorems including warm_start_quadratic_form_exact, giveup_bound_below_tau_implies_prune, and cut_zone_floor_at_one (ALL_ZERO_BAD)
