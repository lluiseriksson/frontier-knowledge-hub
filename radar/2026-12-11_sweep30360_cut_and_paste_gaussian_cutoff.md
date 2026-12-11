# Sweep #30360 — Gaussian limit profiles for cut-and-paste processes (`arXiv:2612.17338`, Cycle #3454)

- **Date:** 2026-12-11
- **Paper:** *Gaussian limit profiles for cut-and-paste processes*, `arXiv:2612.17338` (`Probability (math.PR); Combinatorics (math.CO)`)
- **Contribution:** [#27209 — `contributions/2026-12-11_cut_and_paste_gaussian_cutoff/NOTE.md`](../contributions/2026-12-11_cut_and_paste_gaussian_cutoff/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30265` | **Verifier SHA-256:** `168655b3070c2c580f88cd7df9e074369cb6c686e960b3e11bf8a5aea71657df`
- **Verification:** **CLEAN PASS** — `python -W error verify_cut_and_paste_gaussian_cutoff.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CutAndPasteGaussianCutoff.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Markov-mixing suites confirming transpose-reversal & diameter contraction, exact 8-state Bose-Einstein detailed balance, and Var(Z_n) moment identity
- Formalized 20 Init-only Lean 4.36.0 theorems including row_stochastic_product_closure, two_state_contraction_factor, and variance_centered_square_identity (ALL_ZERO_BAD)
