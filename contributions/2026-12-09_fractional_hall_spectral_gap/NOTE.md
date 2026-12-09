# Fractional Hall conductance in quantum spin systems (`arXiv:2612.10740`)

- **Cycle:** `#2449` | **Contrib:** `#20575` | **Sweep:** `#22681`
- **Opportunity ID:** `OPP-2026-12-09-22271`
- **Domain:** `Quantum Spin Fractional Hall Conductance & Spectral Gaps (math-ph)`
- **Python Verifier (`-W error`):** [`verify_fractional_hall_spectral_gap.py`](./verify_fractional_hall_spectral_gap.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=92277f74de805eb59f3949f886474126d650075f2cfa857419f4cf4651cd8fd7`
- **Lean 4.36.0 Module:** [`lean/FractionalHallSpectralGap.lean`](./lean/FractionalHallSpectralGap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact two-state spectral variance identity varNum2 = p1*p2*(a1 - a2)^2 >= 0, gap lower bound nonnegativity, and charge additivity.

- Verified 3 exact-Q spectral gap variance inequality, Hall charge conservation, and rational fractional Chern lattice checks
- Formalized 20 Init-only Lean 4.36.0 theorems including var_num2_lagrange, var_num2_nonneg, and site_active_symm (ALL_ZERO_BAD)
