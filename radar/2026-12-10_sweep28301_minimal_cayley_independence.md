# Sweep #28301 — Minimal Cayley graphs with vanishing independence ratio and large girth (`arXiv:2612.08869`, Cycle #3175)

- **Date:** 2026-12-10
- **Paper:** *Minimal Cayley graphs with vanishing independence ratio and large girth*, `arXiv:2612.08869` (`Combinatorics / Group Theory (math.CO; math.GR)`)
- **Contribution:** [#25430 — `contributions/2026-12-10_minimal_cayley_independence/NOTE.md`](../contributions/2026-12-10_minimal_cayley_independence/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28206` | **Verifier SHA-256:** `910ae55692ee504a18ae251b0888336a0b84f1b1fe759c21b743f3577940e1f8`
- **Verification:** **CLEAN PASS** — `python -W error verify_minimal_cayley_independence.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MinimalCayleyIndependence.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact Cayley-spectral suites confirming C_5 Rayleigh quotient -4/3, affine matrix conjugation (E*y, I), and tight K_n Hoffman bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including hoffman_test_norm_identity, hoffman_indep_cleared, and group_order_divides (ALL_ZERO_BAD)
