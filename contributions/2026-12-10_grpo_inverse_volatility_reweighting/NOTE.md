# One Order, One Vote: How GRPO's Reward Normalization Reweights an Execution Desk, Measured Exactly (`arXiv:2612.09851`)

- **Cycle:** `#2810` | **Contrib:** `#23200` | **Sweep:** `#25711`
- **Opportunity ID:** `OPP-2026-12-10-25616`
- **Domain:** `Quantitative Finance & RL Policy Optimization, GRPO Reweighting (q-fin.TR, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_grpo_reweighting.py`](./verify_grpo_reweighting.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2151e1e56559ae6b3f73991dbe7552953a2a4bd1e47a371c648370dd7de203ad`
- **Lean 4.36.0 Module:** [`lean/GRPOOrderVote.lean`](./lean/GRPOOrderVote.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies GRPO affine scale-blindness (norm-sq [18/13..0]), exact 2-order relative excess desk cost (a1-a2)^2/(4*a1*a2) ([0, 16/9, 1/168, 9801/400]), and 4th Gaussian moments (454891/1500625).

- Verified 3 exact-Q suites covering GRPO scale invariance vs RLOO linearity, unbounded two-order relative cost excess formula, and exact 4th-order exploration moments
- Formalized 20 Init-only Lean 4.36.0 theorems including affine_center_invariance, desk_gap_nonneg, and moment4_symm_one_minus (ALL_ZERO_BAD)
