# Congruence Families of X_{ns}^+(l): Constructive Lean 4 GL_2(F_l) Cartan-Normalizer Index Formulas, Brahmagupta-Fibonacci Norm & Galois-Involution Automorphism Law

- **Original Paper:** John Moon-Black, [arXiv:2612.00111](https://arxiv.org/abs/2612.00111)
- **Date (UTC):** 2026-12-03T02:44:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8d2be87cc9385b84`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nonsplit_cartan.py`](src/verify_nonsplit_cartan.py), [`lean/NonSplitCartan.lean`](lean/NonSplitCartan.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

John Moon-Black ([arXiv:2612.00111](https://arxiv.org/abs/2612.00111), *Congruence Families of `X_{ns}^+(ℓ)`*) studies elliptic curves whose mod-`ℓ` Galois image lies in the normalizer `N_{ns}(ℓ)` of a non-split Cartan subgroup of `GL_2(𝔽_ℓ)` and the resulting constraints on mod-`p` images.

## Our Verified Contribution

1. **Exact `GL_2(𝔽_ℓ)` Cartan-Normalizer Index Formulas, Determinant Norm Multiplicativity & Galois-Involution Law (Lean 4 `2/2`, `0 Classical.choice`):** Proves constructively for EVERY odd `ℓ = 2 k + 1` and non-square parameter `δ : Int`: (a) exact modular-curve index factorizations `|GL_2(𝔽_ℓ)| = 2(ℓ^2 - 1) * (ℓ(ℓ-1)/2) = 2(ℓ-1)^2 * (ℓ(ℓ+1)/2)` with exact split-vs-nonsplit index gap `[GL_2 : N_s] - [GL_2 : N_{ns}] = ℓ`; and (b) for non-split Cartan matrices `M_δ(a, b) = [[a, δ b], [b, a]]`: exact Brahmagupta–Fibonacci norm multiplicativity `det(M_1 M_2) = det(M_1) det(M_2)`, involutive Galois conjugation `J M(a,b) J = M(a,-b)`, homomorphism law `J (M_1 M_2) J = (J M_1 J)(J M_2 J)`, and determinant invariance.
2. **224-Check Odd-Prime `N_{ns}(ℓ)` & `GL_2(𝔽_ℓ)` Audit (Python `0/0/0`):** Audits 24 odd primes `ℓ = 3..97` for exact `GL_2 / N_{ns} / N_s` indices and explicitly constructs `C_{ns}(ℓ)` and `N_{ns}(ℓ)` for `ℓ ∈ {3, 5, 7, 11}` (200 Galois-normalizer checks).
