# Supersymmetric Structure of the Stochastic Stuart-Landau Oscillator (`arXiv:2612.09433`)

- **Cycle:** `#2959` | **Contrib:** `#24104` | **Sweep:** `#26750`
- **Opportunity ID:** `OPP-2026-12-10-26655`
- **Domain:** `High Energy Theory, Mathematical Physics & Quantum Physics (hep-th; math-ph; quant-ph)`
- **Python Verifier (`-W error`):** [`verify_stuart_landau_susy.py`](./verify_stuart_landau_susy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5b422592acdc92969f464347347c0f7710a9cacf73292ea14afd8cabeff2dab3`
- **Lean 4.36.0 Module:** [`StuartLandauSUSY.lean`](./StuartLandauSUSY.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Stuart-Landau vector field radial-curl splitting eq:drift, exact orthogonality of rotational term omega(-y, x), Mexican-hat double-well completion of squares 4*(U(r) - U_min) = (r^2 - a^2)^2 eq:U, and limit-cycle expansion/contraction sign laws.

- Verified 3 exact-Q suites covering radial drift projection, Mexican-hat quartic potential global minimum -a^4/4, and inner/outer radial sign dynamics
- Formalized 20 Init-only Lean 4.36.0 theorems including stuart_landau_radial_drift, mexican_hat_complete_square, and mexican_hat_minimum_bound (ALL_ZERO_BAD)
