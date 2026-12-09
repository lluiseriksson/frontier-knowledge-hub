# Kerr-modified three-wave resonant interactions: gain plateaus, explosive-modulational transitions and stabilization (`arXiv:2612.10845`)

- **Cycle:** `#2394` | **Contrib:** `#20520` | **Sweep:** `#22626`
- **Opportunity ID:** `OPP-2026-12-09-22216`
- **Domain:** `Kerr-Modified Three-Wave Resonant Interactions (nlin.PS, math-ph)`
- **Python Verifier (`-W error`):** [`verify_kerr_three_wave_plateau.py`](./verify_kerr_three_wave_plateau.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9688cc839e5bee9d42ce3da53015b787ea900eb6c1981da1e7ed54c0f31be838`
- **Lean 4.36.0 Module:** [`lean/KerrThreeWavePlateau.lean`](./lean/KerrThreeWavePlateau.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Kerr three-wave gain plateau criterion A_j > T_j, skew-symmetric group-velocity scaling c1*c2*(c1-c2), and stabilization shift.

- Verified 3 exact-Q gain plateau dichotomy A_j > T_j, canonical group-velocity invariant skew-symmetry, and Kerr discriminant checks
- Formalized 20 Init-only Lean 4.36.0 theorems including plateauMargin_pos_of_lt, groupVelProd_skew, and groupVelProd_scale (ALL_ZERO_BAD)
