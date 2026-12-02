# Central & Proper Central Codimensions: Constructive Lie-Nilpotent Rank-Nullity Telescope, Sharpness Algebras & Direct E_2 Linear-Algebra Audit

- **Original Paper:** Wesley Quaresma Cota & Filiphe Veiga, [arXiv:2612.02282](https://arxiv.org/abs/2612.02282)
- **Date (UTC):** 2026-12-02T22:32:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b96c6d574c5f53d6`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_central_codimensions_lie.py`](src/verify_central_codimensions_lie.py), [`lean/CentralCodimensionsLie.lean`](lean/CentralCodimensionsLie.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wesley Quaresma Cota and Filiphe Veiga ([arXiv:2612.02282](https://arxiv.org/abs/2612.02282), *Central and proper central codimensions: polynomial growth and stable multiplicities*) prove Theorem `thm:central-ordinary-comparison` (`c_n(A) <= 1 + n*c^z_{n-1}(A) + C(n,2)*c^z_{n-2}(A)`), Corollary `cor:central-polynomial-comparison` (`k <= d <= k + 2` with sharpness examples `E_2, A_7, A_1` in `ex:central-comparison-sharp`), Theorem `thm:proper-ordinary-Lie-comparison` (`delta_n <= c_n <= sum_{j=0}^{k-1} delta_{n+j}` under `[x_1,...,x_{k+1}] in Id(A)`), and Example `ex:comparison-grassmann` for `E_{2k}`.

## Our Verified Contribution

1. **Constructive Lie-Nilpotent Rank-Nullity Telescope (Lean 4):** Proves `dimH 0 <= dimH k + sum_{j=0}^{k-1} delta(n + j)` and Theorem `thm:proper-ordinary-Lie-comparison` (`dimH 0 <= sum_{j=0}^{k-1} delta(n + j)` when `dimH k = 0`) for arbitrary Lie-nilpotency class `k : Nat`.
2. **Universal All-`n` Sharpness Proofs & Zero-Axiom `E_{2k}` Cert (Lean 4):** Proves exact slack `n` on `E_2` and exact `3*C(n,3) = n*C(n-1,2)` bound on `A_7` for ALL `n >= 3`, plus a zero-axiom certificate verifying both comparison theorems across `E_2, E_4, E_6`.
3. **First-Principles Direct `E_2` Evaluation-Matrix Rank Audit (Python `0/0/0`):** Audits `138` Grassmann `E_{2k}` instances (`k = 1..6, n = 3..25`), `28` lengths of `E_2, A_7, A_1`, and directly evaluates all `n!` multilinear monomials on all `4^n` basis tuples of `E_2` (`n = 3, 4`) over `Q` to recover exact `(c_3, c^z_3, delta_3) = (4, 1, 3)` and `(c_4, c^z_4, delta_4) = (7, 1, 6)` from scratch.
