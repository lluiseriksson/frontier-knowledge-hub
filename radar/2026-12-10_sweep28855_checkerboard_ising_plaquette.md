# Sweep #28855 — A single unfrustrated plaquette can slow checkerboard Ising dynamics exponentially (`arXiv:2612.08530`, Cycle #3284)

- **Date:** 2026-12-10
- **Paper:** *A single unfrustrated plaquette can slow checkerboard Ising dynamics exponentially*, `arXiv:2612.08530` (`Data Structures and Algorithms (cs.DS)`)
- **Contribution:** [#25869 — `contributions/2026-12-10_checkerboard_ising_plaquette/NOTE.md`](../contributions/2026-12-10_checkerboard_ising_plaquette/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28760` | **Verifier SHA-256:** `37fa9a7029def42bda5a09df4302740f6d394bd909182362326d6f8964bebe78`
- **Verification:** **CLEAN PASS** — `python -W error verify_checkerboard_ising_plaquette.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CheckerboardIsingPlaquette.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q checkerboard Glauber-Ising suites confirming Hadamard orthogonality J_o^2 = 2*I, closed-form integrated autocorrelation slowdown 7/3 vs 5/3, and spectral gap drop z/2
- Formalized 20 Init-only Lean 4.36.0 theorems including frustrated_gap_strictly_larger, gap_difference_exact, and unfrustrated_tau_positive_numerator (ALL_ZERO_BAD)
