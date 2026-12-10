# Sweep #27757 — Every Hint Is a Hypothesis: Teaching Reasoning Without Imitation (`arXiv:2612.09090`, Cycle #3076)

- **Date:** 2026-12-10
- **Paper:** *Every Hint Is a Hypothesis: Teaching Reasoning Without Imitation*, `arXiv:2612.09090` (`Computer Vision & Machine Learning (cs.CV; cs.LG)`)
- **Contribution:** [#24966 — `contributions/2026-12-10_hint_hypothesis_rl/NOTE.md`](../contributions/2026-12-10_hint_hypothesis_rl/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27662` | **Verifier SHA-256:** `fc7754942a55ede4e5ae6b7f5386e07c52f09a77b902bbc4a0d7b3a2a8a910ca`
- **Verification:** **CLEAN PASS** — `python -W error verify_hint_hypothesis_rl.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HintHypothesisRL.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q RL credit-assignment suites confirming telescoping departure masses, strictly positive Var(g_LOO) - Var(g_split) quadratic coefficients, and Bernoulli variance bound <= 2
- Formalized 20 Init-only Lean 4.36.0 theorems including departure_mass_three_steps, nlong_upper_bound_cleared, and c_e_coeff_identity_cleared (ALL_ZERO_BAD)
