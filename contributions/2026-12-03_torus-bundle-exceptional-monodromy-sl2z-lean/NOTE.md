# Borsuk-Ulam Property on Torus Bundles with Exceptional Monodromy: Constructive Lean 4 Universal SL_2(Z) Lefschetz Formula det(I-M) = 2 - tr(M), Universal Cayley-Hamilton & Zero-Axiom [] Orders 3/4/6 Kernel

- **Original Paper:** Daciberg Lima Goncalves, Vinicius Casteluber Laass, Weslem Liberato Silva, [arXiv:2612.02975](https://arxiv.org/abs/2612.02975)
- **Date (UTC):** 2026-12-03T11:43:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`de186d8a79793ac4`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_torus_bundle_exceptional_monodromy.py`](src/verify_torus_bundle_exceptional_monodromy.py), [`lean/TorusBundleExceptionalMonodromy.lean`](lean/TorusBundleExceptionalMonodromy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daciberg Lima Goncalves, Vinicius Casteluber Laass, and Weslem Liberato Silva ([arXiv:2612.02975](https://arxiv.org/abs/2612.02975), *The Borsuk-Ulam property for homotopy classes on torus bundle over S^1 with exceptional monodromy matrices*) classify the Borsuk-Ulam property on torus bundles over `S^1` with finite-order exceptional `SL_2(Z)` monodromy.

## Our Verified Contribution

1. **Universal `SL_2(Z)` Lefschetz Fixed-Point Formula `det(I - M) = 2 - tr(M)`, Universal 4-Entry `SL_2(Z)` Cayley-Hamilton Theorem `M^2 - tr(M)*M + I = 0` & Zero-Axiom `[]` Exceptional Orders `(4, 3, 6)` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact Lefschetz/torsion formula and Cayley-Hamilton for all unimodular 2x2 matrices, plus exact matrix powers `S^4 = U^3 = T^6 = I` with zero axioms.
2. **Exceptional `SL_2(Z)` Orders `(4, 3, 6)`, 6-Matrix Lefschetz/Cayley-Hamilton & `H_1`-Torsion `(2, 3, 1)` Audit (Python `0/0/0`):** certifies exact finite orders and homology torsion.
