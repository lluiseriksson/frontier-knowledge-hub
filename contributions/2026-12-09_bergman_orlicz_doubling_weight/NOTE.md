# Small Hankel operators on Bergman--Orlicz spaces with doubling weights (`arXiv:2612.10194`)

- **Cycle:** `#2659` | **Contrib:** `#21894` | **Sweep:** `#24225`
- **Opportunity ID:** `OPP-2026-12-09-24130`
- **Domain:** `Complex Variables, Bergman-Orlicz Function Spaces (math.CV)`
- **Python Verifier (`-W error`):** [`verify_bergman_orlicz_doubling_weight.py`](./verify_bergman_orlicz_doubling_weight.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=48805606a1a0d84d37939f4d49f0af39569b7cc3794f3744553e7e2410155794`
- **Lean 4.36.0 Module:** [`lean/BergmanOrliczDoublingWeight.lean`](./lean/BergmanOrliczDoublingWeight.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies dyadic radial halving 1 - (1+r)/2 = (1-r)/2, reverse-doubling contraction step 1 - (1-r)/K in (r, 1), and two-step C1^2 doubling bound.

- Verified 3 exact-Q power-weight doubling constant (C1 = 8), reverse-doubling ratio (C2 = 27), and dyadic trajectory convergence checks
- Formalized 20 Init-only Lean 4.36.0 theorems including dyadic_gap_halving, reverse_step_gt_r, and power_tail_cubic_doubling (ALL_ZERO_BAD)
