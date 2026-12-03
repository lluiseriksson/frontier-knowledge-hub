# Higher Du Bois Singularities for Determinantal Varieties: Constructive Lean 4 Dimension-Codimension Partition, Kempf-Lascoux Small Resolution & Eagon-Northcott Non-LCI Barrier

- **Original Paper:** Hyunsuk Kim, Michael Perlman & Debaditya Raychaudhury, [arXiv:2612.02858](https://arxiv.org/abs/2612.02858)
- **Date (UTC):** 2026-12-03T03:40:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`91cf1cba5dc044d5`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_determinantal_du_bois.py`](src/verify_determinantal_du_bois.py), [`lean/DeterminantalDuBois.lean`](lean/DeterminantalDuBois.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hyunsuk Kim, Michael Perlman, and Debaditya Raychaudhury ([arXiv:2612.02858](https://arxiv.org/abs/2612.02858), *Higher Du Bois singularities for determinantal varieties*) prove that the first Du Bois complex of generic determinantal varieties `D_k(m, n)` is isomorphic to Kahler differentials (first non-LCI class!), the second to reflexive differentials, and the third has non-vanishing higher cohomology for `k >= 2`.

## Our Verified Contribution

1. **Determinantal Dimension-Codimension Partition, Small Resolution & Exact Rank-1 Non-LCI Characterization (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively for ALL `m, n, k`: (a) exact partition `k(m + n - k) + (m - k)(n - k) = m * n` and Kempf-Lascoux small-resolution identity `dim Gr(k, n) + k*m = k(n - k) + k*m = dim D_k`; (b) **exact Eagon-Northcott non-LCI characterization** for rank-1 determinantal varieties `D_1(m, n)` (`m, n >= 2`): minimal `2x2`-minor generator count `C(m, 2)*C(n, 2)` strictly exceeds `codim(D_1) = (m - 1)(n - 1)` **if and only if `4 < m * n`** (i.e. EVERY `(m, n) != (2, 2)` is non-LCI!); and (c) in the `2 <= k < min(m, n)` higher-Du-Bois cohomology regime, `m >= 3, n >= 3`, and `dim D_k >= 8`.
2. **285-Variety Determinantal LCI-vs-Non-LCI Exhaustive Audit (Python `0/0/0`):** Audits ALL `285` generic determinantal varieties `D_k(m, n)` for `2 <= m, n <= 10, 1 <= k < min(m, n)`, confirming `mu(I_{k+1}) == codim(D_k)` iff square hypersurface `(m, m, m - 1)`.
