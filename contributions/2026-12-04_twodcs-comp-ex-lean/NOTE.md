# Two-dimensional Coherent Spectroscopy of Composite Collective Excitations: Constructive Lean 4 Universal Composite Sum-Frequency Peak proving two elementary collective excitations `1 <= w1, w2` produce a nonlinear 2DCS sum peak `w1 + w2` strictly above both fundamentals (`w1 < w1 + w2 ∧ w2 < w1 + w2`) with exact recovery `(w1 + w2) - w1 = w2`.

- **Original Paper:** B. Demazure, G. S. Uhrig, B. Normand, [arXiv:2612.04503](https://arxiv.org/abs/2612.04503)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f116e33dc371eea6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_twodcs_comp_ex.py`](src/verify_twodcs_comp_ex.py), [`lean/TwodcsCompEx.lean`](lean/TwodcsCompEx.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

B. Demazure, G. S. Uhrig, B. Normand ([arXiv:2612.04503](https://arxiv.org/abs/2612.04503), *Two-dimensional Coherent Spectroscopy of Composite Collective Excitations*) study Two-dimensional Coherent Spectroscopy of Composite Collective Excitations.

## Our Verified Contribution

1. **Universal Composite Sum-Frequency Peak proving two elementary collective excitations `1 <= w1, w2` produce a nonlinear 2DCS sum peak `w1 + w2` strictly above both fundamentals (`w1 < w1 + w2 ∧ w2 < w1 + w2`) with exact recovery `(w1 + w2) - w1 = w2`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (2D Coherent Spectroscopy Composite Two-Excitation Sum-Peak Identity) (Python `0/0/0`, `f116e33dc371eea6`):** exact-Q/integer verification.
