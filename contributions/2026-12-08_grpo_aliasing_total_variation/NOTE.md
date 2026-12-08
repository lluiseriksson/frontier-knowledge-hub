# Successful Trajectories Are Not Enough: Understanding Model-Dependent RL in Compositional Reasoning (`arXiv:2612.11363`)

- **Cycle:** `#2166` | **Contrib:** `#18832` | **Sweep:** `#20618`
- **Opportunity ID:** `OPP-2026-12-08-20648`
- **Domain:** `Compositional RL & Structural State Aliasing (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_grpo_aliasing_total_variation.py`](./verify_grpo_aliasing_total_variation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c0fe8530a55c52c7ea24141c66d9c07b40b11f9ef932f48fb137fdeac92d88b2`
- **Lean 4.36.0 Module:** [`lean/GrpoAliasingTotalVariation.lean`](./lean/GrpoAliasingTotalVariation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact total variation contraction TV(P_A, P_B) = rho * TV(P_A^ret, P_B^ret) <= rho and gradient cancellation under state aliasing.

- Verified 3 exact-Q structural-retrieval mixtures confirming simplex conservation and exact TV(P_A, P_B) <= rho contraction
- Formalized 20 Init-only Lean 4.36.0 theorems including mixEntry_diff_eq, mixDiff_le_rho, and jLocalAvg_const (ALL_ZERO_BAD)
