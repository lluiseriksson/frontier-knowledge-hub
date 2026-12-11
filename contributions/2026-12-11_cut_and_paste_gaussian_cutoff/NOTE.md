# Gaussian limit profiles for cut-and-paste processes (`arXiv:2612.17338`)

- **Cycle:** `#3454` | **Contrib:** `#27209` | **Sweep:** `#30360`
- **Opportunity ID:** `OPP-2026-12-11-30265`
- **Domain:** `Probability (math.PR); Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_cut_and_paste_gaussian_cutoff.py`](./verify_cut_and_paste_gaussian_cutoff.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=168655b3070c2c580f88cd7df9e074369cb6c686e960b3e11bf8a5aea71657df`
- **Lean 4.36.0 Module:** [`CutAndPasteGaussianCutoff.lean`](./CutAndPasteGaussianCutoff.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies cut-and-paste random matrix product transpose reversal Q_2 = S_2^T S_1^T & simplex diameter contraction, exact rational Bose-Einstein Markov chain reversibility pi_BE(x) K_BE(x, y) = pi_BE(y) K_BE(y, x) on [2]^3, and matrix-moment variance identity E[Z^2] - E[Z]^2 >= 0.

- Verified 3 exact-Q Markov-mixing suites confirming transpose-reversal & diameter contraction, exact 8-state Bose-Einstein detailed balance, and Var(Z_n) moment identity
- Formalized 20 Init-only Lean 4.36.0 theorems including row_stochastic_product_closure, two_state_contraction_factor, and variance_centered_square_identity (ALL_ZERO_BAD)
