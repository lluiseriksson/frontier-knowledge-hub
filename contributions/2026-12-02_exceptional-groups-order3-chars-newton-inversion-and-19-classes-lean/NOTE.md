# Characters of Exceptional Groups at Order-3 Elements: Constructive Newton Inversion, Zero-Axiom 19-Class Cert (G_2–E_8) & First-Principles 5-Group Root Audit in Lean 4

- **Original Paper:** Chayan Karmakar, [arXiv:2612.01148](https://arxiv.org/abs/2612.01148)
- **Date (UTC):** 2026-12-03T00:04:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`386847259335467f`), Lean 4.36.0 `3/3` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_exceptional_order3_chars.py`](src/verify_exceptional_order3_chars.py), [`lean/ExceptionalOrder3Chars.lean`](lean/ExceptionalOrder3Chars.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chayan Karmakar ([arXiv:2612.01148](https://arxiv.org/abs/2612.01148), *Characters of the complex exceptional groups at elements of order 3*) classifies all `19` conjugacy classes of adjoint order `3` across all five exceptional groups `G_2, F_4, E_6, E_7, E_8` via Kac coordinates (Tables 1–2) and uses multivariate Newton binomial interpolation (`Lemma lem:newton`) to certify `Z_{(p)}`-integrality and exact character formulas.

## Our Verified Contribution

1. **Universal Order-3 Adjoint Formula, Constructive Newton Inversion & Zero-Axiom 19-Class Cert (Lean 4):** Proves `chi_adj(t) = rk + 3*|Phi_t^+| - |Phi^+|`, proves the constructive Newton binomial finite-difference inversion theorem `sum_{k=0}^n C(n, k) * (Delta^k g)(x) = g(x + n)` for ALL `n, x : Nat` and `g : Nat -> Int` (core of `Lemma lem:newton`), and certifies ALL `19` order-3 classes across `G_2, F_4, E_6, E_7, E_8` (every `chi_adj(t)`, Kac marks equation, and Weyl coset index `|W_t| * |W/W_t| = |W|`) with **ZERO axioms (`[]`)**.
2. **First-Principles 5-Group Weyl-Reflection Root-System & Multivariate `Z_{(3)}` Newton Audit (Python `0/0/0`):** Generates ALL five exceptional root systems (`G_2: 6`, `F_4: 24`, `E_6: 36`, `E_7: 63`, `E_8: 120` positive roots) from Bourbaki Cartan matrices via exact Weyl reflections, verifies highest-root marks and all `19/19` Kac-coordinate fixed-root counts & adjoint characters, and audits 2-variable degree-4 Newton `Z_{(3)}`-integrality across `121` `Z^2` points.
