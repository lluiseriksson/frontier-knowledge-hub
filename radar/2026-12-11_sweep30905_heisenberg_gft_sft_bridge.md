# Sweep #30905 — A Bridging Identity Between the Group Fourier Transform and the Strichartz Fourier Transform on the Heisenberg Group (`arXiv:2612.17219`, Cycle #3554)

- **Date:** 2026-12-11
- **Paper:** *A Bridging Identity Between the Group Fourier Transform and the Strichartz Fourier Transform on the Heisenberg Group*, `arXiv:2612.17219` (`Classical Analysis and ODEs (math.CA)`)
- **Contribution:** [#27669 — `contributions/2026-12-11_heisenberg_gft_sft_bridge/NOTE.md`](../contributions/2026-12-11_heisenberg_gft_sft_bridge/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30365` | **Verifier SHA-256:** `79939c992968936e81e08dd79fbd0590dd3e0a4941908ed6d16b760d40c23dc9`
- **Verification:** **CLEAN PASS** — `python -W error verify_heisenberg_gft_sft_bridge.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HeisenbergGftSftBridge.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q harmonic-analysis suites confirming Laguerre projector algebra, Landau fan spacings, and symplectic twisted-convolution antisymmetry
- Formalized 20 Init-only Lean 4.36.0 theorems including symplectic_skew_symmetry, landau_ray_step_two_lam, and bridging_double_factor_eq (ALL_ZERO_BAD)
