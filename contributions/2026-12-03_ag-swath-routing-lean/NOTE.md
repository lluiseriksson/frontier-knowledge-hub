# Coverage-aware routing of agricultural swaths with adjustable endpoints and continuous-curvature turns: Constructive Lean 4 Universal Adjacent-Swath U-Turn Infeasibility (w < 2*R_min) & Skip-Clearance Monotonicity

- **Original Paper:** Wushuai Xue, Mohsen Jalaeian-Farimani, [arXiv:2612.01522](https://arxiv.org/abs/2612.01522)
- **Date (UTC):** 2026-12-03T17:03:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1cc2126ccc52a258`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_ag_swath_routing.py`](src/verify_ag_swath_routing.py), [`lean/AgSwathRouting.lean`](lean/AgSwathRouting.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wushuai Xue, Mohsen Jalaeian-Farimani ([arXiv:2612.01522](https://arxiv.org/abs/2612.01522), *Coverage-aware routing of agricultural swaths with adjustable endpoints and continuous-curvature turns*) jointly optimize swath endpoints and continuous-curvature headland turns for autonomous agricultural field coverage.

## Our Verified Contribution

1. **Universal Adjacent-Swath U-Turn Infeasibility (w < 2*R_min) & Skip-Clearance Monotonicity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Headland Minimum-Skip & Field Pass Decomposition Audit (Python `0/0/0`, `1cc2126ccc52a258`):** exact-Q/integer verification.
