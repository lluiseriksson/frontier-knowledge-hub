# BASIS: Bridging Hard and Soft Semantic IDs for Graph-based Recommendation: Constructive Lean 4 Universal convex-blend enclosure proving `a * sH + (d - a) * sS` lies inside `[d * sS, d * sH]` for `0 <= a <= d` and `sS <= sH`, recovering pure soft at `a = 0` and pure hard at `a = d`

- **Original Paper:** Yang Cao, Wei Zhang, [arXiv:2612.01761](https://arxiv.org/abs/2612.01761)
- **Date (UTC):** 2026-12-04T02:34:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7e2032a31f59b4c0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_basis_hard_soft_sid.py`](src/verify_basis_hard_soft_sid.py), [`lean/BasisHardSoftSid.lean`](lean/BasisHardSoftSid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yang Cao, Wei Zhang ([arXiv:2612.01761](https://arxiv.org/abs/2612.01761), *BASIS: Bridging Hard and Soft Semantic IDs for Graph-based Recommendation*) study BASIS: Bridging Hard and Soft Semantic IDs for Graph-based Recommendation.

## Our Verified Contribution

1. **Universal convex-blend enclosure proving `a * sH + (d - a) * sS` lies inside `[d * sS, d * sH]` for `0 <= a <= d` and `sS <= sH`, recovering pure soft at `a = 0` and pure hard at `a = d` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (BASIS Hard-Soft Semantic ID Convex Interpolation Enclosure) (Python `0/0/0`, `7e2032a31f59b4c0`):** exact-Q/integer verification.
