# Semilinear Symplectic Intersection Distributions: Constructive q-Binomial Theorem, All-Rank Normalization (H Odd/Even) in Lean 4 & Exact Finite-Field Lagrangian Audits

- **Original Paper:** Tomoya Hayata & Takahiro Tsushima, [arXiv:2612.01516](https://arxiv.org/abs/2612.01516)
- **Date (UTC):** 2026-12-03T00:04:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b2d951895cd21f25`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_semilinear_symplectic_dist.py`](src/verify_semilinear_symplectic_dist.py), [`lean/SemilinearSymplecticDist.lean`](lean/SemilinearSymplecticDist.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tomoya Hayata and Takahiro Tsushima ([arXiv:2612.01516](https://arxiv.org/abs/2612.01516), *Intersection distributions of semilinear symplectic maps and a comparison with odd orthogonal groups*) prove Theorem `g:thm:distribution` (`g:eq:distribution`), giving exact closed-form counts `M_i(T)` of `F_{P^H}`-rational Lagrangians `L` with `r - dim(L cap TL) = i` for `H` odd (`Q^{C(i,2)} [r-1 choose i-1]_Q (Q^r+1)`) and `H` even (`Q^{C(i,2)} [r choose i]_Q (Q^i - (-1)^i)`), plus transverse count `g:eq:transverse`.

## Our Verified Contribution

1. **Constructive `q`-Binomial Theorem & Exact All-Rank Lagrangian Normalization (Lean 4):** Defines Gaussian `q`-binomials `qBinom Q n k : Int`, proves both `q`-Pascal recurrences and the full `q`-binomial theorem `sum_{i=0}^n Q^{i(i-1)/2} [n choose i]_Q X^i = prod_{k=0}^{n-1} (1 + X Q^k)` over `Int` for ALL `n, Q, X`, and deduces exact total-Lagrangian normalization `sum_{i=0}^r M_i(T) = prod_{k=1}^r (Q^k + 1)` for BOTH `H` odd and `H` even (`r >= 1`), plus the exact transverse parity gap `Q^{r(r-1)/2}(1 + (-1)^r)`.
2. **First-Principles Finite-Field Lagrangian Enumeration Audit (Python `0/0/0`):** Constructs exact finite fields `F_2, F_3, F_4, F_8, F_9`, builds actual Frobenius-semilinear symplectic maps `T = C o F` whose `charpoly(T^H)` is proved irreducible over `F_p`, enumerates EVERY `K`-rational Lagrangian in `K^{2r}` (`r = 1, 2`, both `H` odd and even, `7` complete enumerations), and confirms `M_i(T)` matches `g:eq:distribution` to the exact integer, plus a `42`-case `(r, Q)` symbolic grid check.
