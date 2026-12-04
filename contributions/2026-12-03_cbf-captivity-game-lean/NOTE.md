# Robust and Nonsmooth Control Barrier Functions Based on Captivity-Escape Games: Constructive Lean 4 Universal nonsmooth composite-barrier safety bound proving a non-negative lower envelope `0 <= m` bounded by two component barriers (`m <= h1`, `m <= h2`) guarantees simultaneous forward safety (`0 <= h1 ∧ 0 <= h2`) on `Int`

- **Original Paper:** Manuel Hess, Janne Bosch, Christopher Bohn, Soeren Hohmann, [arXiv:2612.00793](https://arxiv.org/abs/2612.00793)
- **Date (UTC):** 2026-12-04T07:17:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ea6207f46d0a1313`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cbf_captivity_game.py`](src/verify_cbf_captivity_game.py), [`lean/CbfCaptivityGame.lean`](lean/CbfCaptivityGame.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Manuel Hess, Janne Bosch, Christopher Bohn, Soeren Hohmann ([arXiv:2612.00793](https://arxiv.org/abs/2612.00793), *Robust and Nonsmooth Control Barrier Functions Based on Captivity-Escape Games*) study Robust and Nonsmooth Control Barrier Functions Based on Captivity-Escape Games.

## Our Verified Contribution

1. **Universal nonsmooth composite-barrier safety bound proving a non-negative lower envelope `0 <= m` bounded by two component barriers (`m <= h1`, `m <= h2`) guarantees simultaneous forward safety (`0 <= h1 ∧ 0 <= h2`) on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Captivity-Escape Nonsmooth Min-CBF Joint Safety Invariance) (Python `0/0/0`, `ea6207f46d0a1313`):** exact-Q/integer verification.
