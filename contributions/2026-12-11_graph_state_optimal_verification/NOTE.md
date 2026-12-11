# Optimal Verification of Graph States with Minimal Measurement Settings (`arXiv:2612.17315`)

- **Cycle:** `#3474` | **Contrib:** `#27229` | **Sweep:** `#30380`
- **Opportunity ID:** `OPP-2026-12-11-30285`
- **Domain:** `Quantum Physics (quant-ph); Mathematical Physics (math-ph)`
- **Python Verifier (`-W error`):** [`verify_graph_state_optimal_verification.py`](./verify_graph_state_optimal_verification.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=28f12b54e61e189180ed1423dc7a1c352a6679a3282c3e63b28d95c317990e58`
- **Lean 4.36.0 Module:** [`GraphStateOptimalVerification.lean`](./GraphStateOptimalVerification.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact GHZ gap-setting tradeoff nu(GHZ_n, s) = 2 / (3 + B_{n-1}(s - 1)) hitting 2/3 at 2^{n-1}+1 settings and 1/2 for X/Z-only bias 1 (eq:ghztradeoff), biadjacency B*B^T == I (mod 2) criterion on connected 8-qubit K_{4,4}-4K_2 achieving s(G)=3 (eq:csscriterion), and piecewise linear gap saturation.

- Verified 3 exact-Q graph-state suites confirming GHZ Fourier-bias spectral gap tradeoff, F_2 orthogonal biadjacency s(G)=3 construction, and budget gap saturation
- Formalized 20 Init-only Lean 4.36.0 theorems including ghz_tradeoff_le_two_thirds, worst_case_lower_le_upper_n_ge_2, and css_4x4_diag_odd (ALL_ZERO_BAD)
