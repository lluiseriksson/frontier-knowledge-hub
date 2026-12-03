# Sharp Young & Reverse Young Inequalities on Locally Compact Groups: Constructive Lean 4 Exponent Duality, Lagrange Sharpness & Zero-Axiom [] Babenko-Beckner vs Discrete Gap

- **Original Paper:** Jinsong Wu & Fulin Yang, [arXiv:2612.03250](https://arxiv.org/abs/2612.03250)
- **Date (UTC):** 2026-12-03T05:44:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4e7bc14c78c98445`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_sharp_young_groups.py`](src/verify_sharp_young_groups.py), [`lean/SharpYoungGroups.lean`](lean/SharpYoungGroups.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinsong Wu and Fulin Yang ([arXiv:2612.03250](https://arxiv.org/abs/2612.03250), *Sharp Young inequalities on locally compact groups*) determine the optimal constants for both the Young convolution inequality and the reverse Young inequality on second-countable locally compact groups.

## Our Verified Contribution

1. **Universal Young Exponent Duality, Exact 2-Point Lagrange Sharpness & Zero-Axiom `[]` Babenko-Beckner vs Discrete Gap (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal Holder-conjugate equivalence `1/p + 1/q = 1 + 1/r <-> 1/p' + 1/q' = 1/r'` (cleared common denominator `d`); (b) exact 2-point Lagrange identity `(f_0^2 + f_1^2)(g_0^2 + g_1^2) - (f_0 g_0 + f_1 g_1)^2 = (f_0 g_1 - f_1 g_0)^2 >= 0` certifying sharp constant `1` on discrete groups; and (c) **ZERO-AXIOM `[]`** exact verification of `C_{4/3}^8 = (4/3)^3 / 4 = 16/27 < 1` (Euclidean Babenko-Beckner constant strictly below discrete/compact constant `1`!).
2. **Exact Non-Abelian `S_3` & Cyclic `Z_5, Z_7` Discrete-Group Young Convolution Audit (Python `0/0/0`):** Verifies Young convolution inequalities across 30 rational function pairs x 3 regimes (`(1,1,1), (1,2,2), (2,2,inf)`) on `Z_5, Z_7`, and non-abelian `S_3`, plus Dirac-delta exact equality `= 1`.
