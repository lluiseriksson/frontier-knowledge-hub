# Physics-guided inverse design of integrated photonic equalisers (`arXiv:2612.11161`)

- **Cycle:** `#2256` | **Contrib:** `#19192` | **Sweep:** `#21153`
- **Opportunity ID:** `OPP-2026-12-08-21183`
- **Domain:** `Integrated Photonics & Rank-1 Quadratic Readout (physics.optics)`
- **Python Verifier (`-W error`):** [`verify_photonic_equaliser_rank_one_kernel.py`](./verify_photonic_equaliser_rank_one_kernel.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5830a41f1f28d0f33f0b21b9bb9e1076f244b571580fda818685abdc68a4125b`
- **Lean 4.36.0 Module:** [`lean/PhotonicEqualiserRankOneKernel.lean`](./lean/PhotonicEqualiserRankOneKernel.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies complex photodiode rank-1 interference law |w1 x1 + w2 x2|^2 = |w1 x1|^2 + |w2 x2|^2 + 2 Re((w1 x1)(w2 x2)*) and U(1) global phase invariance.

- Verified 3 exact-Q complex optical field vectors confirming rank-1 photodiode readout energy and destructive/constructive nulling
- Formalized 20 Init-only Lean 4.36.0 theorems including pdPower_eq_pdInterf, pdPower_global_phase_i, and pdPower_constructive (ALL_ZERO_BAD)
