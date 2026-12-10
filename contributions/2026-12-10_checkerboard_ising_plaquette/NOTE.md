# A single unfrustrated plaquette can slow checkerboard Ising dynamics exponentially (`arXiv:2612.08530`)

- **Cycle:** `#3284` | **Contrib:** `#25869` | **Sweep:** `#28855`
- **Opportunity ID:** `OPP-2026-12-10-28760`
- **Domain:** `Data Structures and Algorithms (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_checkerboard_ising_plaquette.py`](./verify_checkerboard_ising_plaquette.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=37fa9a7029def42bda5a09df4302740f6d394bd909182362326d6f8964bebe78`
- **Lean 4.36.0 Module:** [`CheckerboardIsingPlaquette.lean`](./CheckerboardIsingPlaquette.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies orthogonal Hadamard plaquette square J_o^2 = 2 I_2 and exact geometric autocorrelation gap tau_e(1/2) = 7/3 > tau_o(1/2) = 5/3 (eq:lags), convex-weighted mean time tau_bar(z, f) = (2+z)/(2-z) + 2*f*z^2/((2-z)(1-z)) (eq:product), and spectral gap drop z/2 > 0.

- Verified 3 exact-Q checkerboard Glauber-Ising suites confirming Hadamard orthogonality J_o^2 = 2*I, closed-form integrated autocorrelation slowdown 7/3 vs 5/3, and spectral gap drop z/2
- Formalized 20 Init-only Lean 4.36.0 theorems including frustrated_gap_strictly_larger, gap_difference_exact, and unfrustrated_tau_positive_numerator (ALL_ZERO_BAD)
