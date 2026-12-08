# Two Central Limit Theorems for the Riemann Zeta Function (`arXiv:2612.11409`)

- **Cycle:** `#1830` | **Contrib:** `#18341` | **Sweep:** `#19837`
- **Opportunity ID:** `OPP-2026-12-08-19867`
- **Domain:** `Analytic Number Theory & Riemann Zeta (math.NT)`
- **Python Verifier (`-W error`):** [`verify_two_clts_riemann_zeta.py`](./verify_two_clts_riemann_zeta.py) — `CHECKS=37`, `OVERALL: ALL PASS`, `CERT_SHA256=13a23aa4e8f74bebc52b83cc8c74d68ce9a564ac4183b4fab051f6cec648081f`
- **Lean 4.36.0 Module:** [`lean/TwoCltsRiemannZeta.lean`](./lean/TwoCltsRiemannZeta.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves central limit theorems for smoothed Hardy Z(u) and Z(u)^2 observables over windows h_1 << T^{1/4} and h_2 << T^{1/2} with Gaussian tails and triangular phase periodicity.

- Verified exact Q smoothing scale hierarchy h_1 << T^{1/4} << T^{1/2}, Machin pi-squared variance comparison 8 < pi^2, and period-4 stationary-phase signs (-1)^{m(m+1)/2}
- Formalized 20 Init-only Lean 4.36.0 theorems for inductive period-4 invariance of triangular phases, window power gaps, and variance monotonicity (ALL_ZERO_BAD)
