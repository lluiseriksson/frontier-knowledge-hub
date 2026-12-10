# Hilbert's 14th problem for G_a x G_a (`arXiv:2612.09366`)

- **Cycle:** `#2978` | **Contrib:** `#24123` | **Sweep:** `#26769`
- **Opportunity ID:** `OPP-2026-12-10-26674`
- **Domain:** `Algebraic Geometry & Commutative Algebra (math.AG; math.AC)`
- **Python Verifier (`-W error`):** [`verify_hilbert14_ga_ga.py`](./verify_hilbert14_ga_ga.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c6d0833cfa8a6626e269234b6563461bb1bdfbdc90d1c62c66923e249c13278b`
- **Lean 4.36.0 Module:** [`Hilbert14GaSquared.lean`](./Hilbert14GaSquared.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Jordan block N_6 nilpotency eq:jordan-pairs, nef divisor intersection D^2 = 12 for D = 5H - 2E_p - 3E_q eq:nef-divisor, elliptic surface lattice F^2 = L^2 = 0, L.F = 2 thm:ordinary, and Pell sqrt(5) vanishing brackets eq:six-vanishing.

- Verified 3 exact integer suites covering 6x6 nilpotent Jordan matrices, blowup/surface intersection numbers, and d=1..29 Pell sqrt(5) brackets
- Formalized 20 Init-only Lean 4.36.0 theorems including blowup_nef_divisor_D2, ordinary_surface_self_int, and pell_sqrt5_strict_gap_step (ALL_ZERO_BAD)
