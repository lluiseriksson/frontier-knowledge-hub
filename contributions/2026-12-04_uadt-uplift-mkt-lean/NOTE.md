# UADT: Uplift-Aware Decision Transformer for Budget-Constrained Sequential Marketing Incentive Allocation: Constructive Lean 4 Universal Sequential Incentive Budget Conservation proving three-round marketing spends `s1 + s2 + s3 <= bCap` preserve non-negative reserve `bCap - (s1 + s2 + s3)` and intermediate feasibility `s1 + s2 <= bCap`

- **Original Paper:** Zixing Shi, Yilei Zhao, Hua Wei, Shijiao Yu, Peng Li, Tianzhu Wei, Junjun Zhang, [arXiv:2612.05359](https://arxiv.org/abs/2612.05359)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a387c7aef25ddf76`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_uadt_uplift_mkt.py`](src/verify_uadt_uplift_mkt.py), [`lean/UadtUpliftMkt.lean`](lean/UadtUpliftMkt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zixing Shi, Yilei Zhao, Hua Wei, Shijiao Yu, Peng Li, Tianzhu Wei, Junjun Zhang ([arXiv:2612.05359](https://arxiv.org/abs/2612.05359), *UADT: Uplift-Aware Decision Transformer for Budget-Constrained Sequential Marketing Incentive Allocation*) study UADT: Uplift-Aware Decision Transformer for Budget-Constrained Sequential Marketing Incentive Allocation.

## Our Verified Contribution

1. **Universal Sequential Incentive Budget Conservation proving three-round marketing spends `s1 + s2 + s3 <= bCap` preserve non-negative reserve `bCap - (s1 + s2 + s3)` and intermediate feasibility `s1 + s2 <= bCap` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (UADT Uplift-Aware Sequential Marketing Incentive Budget-Feasibility Bound) (Python `0/0/0`, `a387c7aef25ddf76`):** exact-Q/integer verification.
