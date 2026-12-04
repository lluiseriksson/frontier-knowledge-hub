# Escaping Local Minima in T-Count Post-Optimization: Full-Signature TODD Nullspace Walks and Anchored Reed-Muller 4-Cube Search: Constructive Lean 4 Universal T-count post-optimization telescoping proving successive reductions `t2 <= t1 <= t0` yield exact cumulative non-Clifford T-gate savings `(t0 - t1) + (t1 - t2) = t0 - t2`

- **Original Paper:** Haosen Wang, [arXiv:2612.03497](https://arxiv.org/abs/2612.03497)
- **Date (UTC):** 2026-12-04T04:51:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a745c53e01d33ad9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_todd_tcount_rank.py`](src/verify_todd_tcount_rank.py), [`lean/ToddTcountRank.lean`](lean/ToddTcountRank.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haosen Wang ([arXiv:2612.03497](https://arxiv.org/abs/2612.03497), *Escaping Local Minima in T-Count Post-Optimization: Full-Signature TODD Nullspace Walks and Anchored Reed-Muller 4-Cube Search*) study Escaping Local Minima in T-Count Post-Optimization: Full-Signature TODD Nullspace Walks and Anchored Reed-Muller 4-Cube Search.

## Our Verified Contribution

1. **Universal T-count post-optimization telescoping proving successive reductions `t2 <= t1 <= t0` yield exact cumulative non-Clifford T-gate savings `(t0 - t1) + (t1 - t2) = t0 - t2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Clifford+T TODD Nullspace-Walk T-Count Reduction & Reed-Muller 4-Cube Bound) (Python `0/0/0`, `a745c53e01d33ad9`):** exact-Q/integer verification.
