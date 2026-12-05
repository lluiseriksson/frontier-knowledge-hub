# Probing Regular Black Holes Through Their Explosions: Constructive Lean 4 Universal Regular-Remnant Mass Conservation proving a regular black hole leaving positive zero-temperature core remnant `1 <= mRem < mInit` radiates strictly less than its full initial mass `mInit - mRem < mInit` with positive radiated yield `1 <= mInit - mRem` and `(mInit - mRem) + mRem = mInit`.

- **Original Paper:** Michael J. Baker, Joaquim Iguaz Juan, Aidan Symons, Andrea Thamm, [arXiv:2612.06246](https://arxiv.org/abs/2612.06246)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5ffcdccd71fe5883`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_reg_bh_explod.py`](src/verify_reg_bh_explod.py), [`lean/RegBhExplod.lean`](lean/RegBhExplod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Michael J. Baker, Joaquim Iguaz Juan, Aidan Symons, Andrea Thamm ([arXiv:2612.06246](https://arxiv.org/abs/2612.06246), *Probing Regular Black Holes Through Their Explosions*) study Probing Regular Black Holes Through Their Explosions.

## Our Verified Contribution

1. **Universal Regular-Remnant Mass Conservation proving a regular black hole leaving positive zero-temperature core remnant `1 <= mRem < mInit` radiates strictly less than its full initial mass `mInit - mRem < mInit` with positive radiated yield `1 <= mInit - mRem` and `(mInit - mRem) + mRem = mInit`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Regular Black-Hole Evaporation Remnant-Plus-Explosion Mass Budget) (Python `0/0/0`, `5ffcdccd71fe5883`):** exact-Q/integer verification.
