# A Bridging Identity Between the Group Fourier Transform and the Strichartz Fourier Transform on the Heisenberg Group (`arXiv:2612.17219`)

- **Cycle:** `#3554` | **Contrib:** `#27669` | **Sweep:** `#30905`
- **Opportunity ID:** `OPP-2026-12-11-30365`
- **Domain:** `Classical Analysis and ODEs (math.CA)`
- **Python Verifier (`-W error`):** [`verify_heisenberg_gft_sft_bridge.py`](./verify_heisenberg_gft_sft_bridge.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=79939c992968936e81e08dd79fbd0590dd3e0a4941908ed6d16b760d40c23dc9`
- **Lean 4.36.0 Module:** [`HeisenbergGftSftBridge.lean`](./HeisenbergGftSftBridge.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Heisenberg GFT-SFT Weyl bridging identities (thm:weylbridge, eq:weylplancherel, R_k): spectral projection P_k idempotence & orthogonality, Landau ray progression tau = (2k + n)*|lam|, and symplectic twisted-convolution skew-symmetry.

- Verified 3 exact-Q harmonic-analysis suites confirming Laguerre projector algebra, Landau fan spacings, and symplectic twisted-convolution antisymmetry
- Formalized 20 Init-only Lean 4.36.0 theorems including symplectic_skew_symmetry, landau_ray_step_two_lam, and bridging_double_factor_eq (ALL_ZERO_BAD)
