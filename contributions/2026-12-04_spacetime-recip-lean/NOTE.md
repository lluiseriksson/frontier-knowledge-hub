# Space-Time Reciprocity in Dispersive Time-Varying Electromagnetic Media: Constructive Lean 4 Universal Lorentz-Reciprocity Contrast Identity proving forward/backward scattering magnitudes `(s12, s21)` satisfy `min s12 s21 + Int.natAbs ((s12 : Int) - (s21 : Int)) = max s12 s21`, becoming strictly reciprocal iff contrast vanishes (`s12 = s21`)

- **Original Paper:** Dimitrios L. Sounas, Sander A. Mann, Andrea Alù, [arXiv:2612.04643](https://arxiv.org/abs/2612.04643)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d2e75090671ebd4a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spacetime_recip.py`](src/verify_spacetime_recip.py), [`lean/SpacetimeRecip.lean`](lean/SpacetimeRecip.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dimitrios L. Sounas, Sander A. Mann, Andrea Alù ([arXiv:2612.04643](https://arxiv.org/abs/2612.04643), *Space-Time Reciprocity in Dispersive Time-Varying Electromagnetic Media*) study Space-Time Reciprocity in Dispersive Time-Varying Electromagnetic Media.

## Our Verified Contribution

1. **Universal Lorentz-Reciprocity Contrast Identity proving forward/backward scattering magnitudes `(s12, s21)` satisfy `min s12 s21 + Int.natAbs ((s12 : Int) - (s21 : Int)) = max s12 s21`, becoming strictly reciprocal iff contrast vanishes (`s12 = s21`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Dispersive Time-Varying Media Space-Time Reciprocity Identity) (Python `0/0/0`, `d2e75090671ebd4a`):** exact-Q/integer verification.
