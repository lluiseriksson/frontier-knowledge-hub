# Ozone Groups & Gorenstein Rings of Type B_2 Quantized Algebras: Pfaffian Determinant, Nakayama Triviality & 4-Quadrant Independence in Lean 4

- **Original Paper:** James Gómez & Helbert Venegas, [arXiv:2612.02070](https://arxiv.org/abs/2612.02070)
- **Date (UTC):** 2026-12-02T22:32:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`76d23fb416e6a6c4`), Lean 4.36.0 `7/7` (`0 Classical.choice`, `2` axiom-free)
- **Files:** [`src/verify_ozone_b2_gorenstein.py`](src/verify_ozone_b2_gorenstein.py), [`lean/OzoneB2Gorenstein.lean`](lean/OzoneB2Gorenstein.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

James Gómez and Helbert Venegas ([arXiv:2612.02070](https://arxiv.org/abs/2612.02070), *Ozone groups, centers and Gorenstein invariant rings of two-parameter quantized algebras of type B_2*) prove Theorem `thm:A` (diagonal ozone group `Oz(A)`, homological determinant `hdet(psi_{alpha,beta}) = alpha^3 beta^4`, AS-Gorensteinness of `A^{Oz(A)}` iff `t^delta = 1`, Nakayama automorphism `psi_{t^4, t^{-3}} = Ad_{(X_3 Z')^{-1}}`, Calabi-Yau iff `rs = 1`), Theorem `thm:B` (center Gorenstein iff `N | n` and `N` or `n/N` is odd; regular iff `N = n`; mutual independence of Gorensteinness of `Z(A)` and AS-Gorensteinness of `A^{Oz(A)}`), and Equation `eq:H` / Lemma `lem:lattice`.

## Our Verified Contribution

1. **Exact `4x4` Commutation Matrix Identities (Lean 4):** Proves skew-orthogonality `u^T H v + v^T H u = 0`, the exact Nakayama conjugation identity `H * (0,0,-1,-1)^T = -P^T * (4*t0, -3*t0)^T` together with `hdet` triviality `3*(4*t0) + 4*(-3*t0) = 0`, and the factored Pfaffian-squared determinant identity `det(H) = (2 * t0 * (t0 - 2*b))^2` for ALL `b, t0 : Int`.
2. **Complete Implication Graph & Zero-Axiom 4-Quadrant Certificate (Lean 4):** Proves `CY => Z_Gor ∧ Oz_ASGor` (zero-axiom!), `Z_Reg => Z_Gor`, and for all odd `n` that `Oz_ASGor <=> CY (N = 1)`; certifies all four Theorem `thm:B`(3) quadrants via minimal witnesses `(3,1) [TT], (3,3) [TF], (4,2) [FT], (3,2) [FF]` (zero-axiom).
3. **Modular Lattice & `24x24` Quadrant Audit (Python `0/0/0`):** Verifies `det(H) = (Pf H)^2` across `169` `(b, t0)` pairs, verifies Lemma `lem:lattice` `(P * ker H)^perp = {g : P^T g in im H}` on `5` modular `(Z/ell)^4` tori (confirming the Nakayama automorphism always lies in `Oz(A)`), and classifies all `576` `(n, N)` pairs (`TT=30, TF=40, FT=6, FF=500`).
