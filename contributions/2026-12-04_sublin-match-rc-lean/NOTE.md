# Giving Sublinear Matching Algorithms a Reality Check: Constructive Lean 4 Universal Matching-Cardinality Ceiling proving any vertex-disjoint matching covering `2 * m <= n` vertices satisfies `m <= n / 2` and exact unmatched-vertex conservation `2 * m + (n - 2 * m) = n`

- **Original Paper:** Dominick Banasik, Alexander Bhalla, Varsha Dani, Thomas P. Hayes, Yixiao Huang, Jimmy Li, Seth Pettie, Yongrui Yu, [arXiv:2612.06127](https://arxiv.org/abs/2612.06127)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4ca6a80fe8c3f146`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sublin_match_rc.py`](src/verify_sublin_match_rc.py), [`lean/SublinMatchRc.lean`](lean/SublinMatchRc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dominick Banasik, Alexander Bhalla, Varsha Dani, Thomas P. Hayes, Yixiao Huang, Jimmy Li, Seth Pettie, Yongrui Yu ([arXiv:2612.06127](https://arxiv.org/abs/2612.06127), *Giving Sublinear Matching Algorithms a Reality Check*) study Giving Sublinear Matching Algorithms a Reality Check.

## Our Verified Contribution

1. **Universal Matching-Cardinality Ceiling proving any vertex-disjoint matching covering `2 * m <= n` vertices satisfies `m <= n / 2` and exact unmatched-vertex conservation `2 * m + (n - 2 * m) = n` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sublinear Graph-Matching Maximum-Cardinality Vertex-Disjointness Bound) (Python `0/0/0`, `4ca6a80fe8c3f146`):** exact-Q/integer verification.
