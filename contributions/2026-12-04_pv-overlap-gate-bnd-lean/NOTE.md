# Do Longer Site Histories and Neighbour Data Add Up? Overlapping Information In Short-term Photovoltaic Forecasting and Sample-conditioned Input Gating: Constructive Lean 4 Universal redundant-information sub-additivity proving whenever site history and neighbor PV sensors share positive mutual overlap (`1 <= ov <= s + n`), net joint information strictly falls below naive sum (`(s + n) - ov < s + n`)

- **Original Paper:** Sun Ze, Zhou Liguo, Xu Yuqing, Yu Lei, Jiang Mingming, Alois Knoll, [arXiv:2612.01034](https://arxiv.org/abs/2612.01034)
- **Date (UTC):** 2026-12-04T12:05:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`038096c04fc8fd28`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pv_overlap_gate_bnd.py`](src/verify_pv_overlap_gate_bnd.py), [`lean/PvOverlapGateBnd.lean`](lean/PvOverlapGateBnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sun Ze, Zhou Liguo, Xu Yuqing, Yu Lei, Jiang Mingming, Alois Knoll ([arXiv:2612.01034](https://arxiv.org/abs/2612.01034), *Do Longer Site Histories and Neighbour Data Add Up? Overlapping Information In Short-term Photovoltaic Forecasting and Sample-conditioned Input Gating*) study Do Longer Site Histories and Neighbour Data Add Up? Overlapping Information In Short-term Photovoltaic Forecasting and Sample-conditioned Input Gating.

## Our Verified Contribution

1. **Universal redundant-information sub-additivity proving whenever site history and neighbor PV sensors share positive mutual overlap (`1 <= ov <= s + n`), net joint information strictly falls below naive sum (`(s + n) - ov < s + n`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Photovoltaic Site-and-Neighbor Overlapping-Information Sub-Additivity) (Python `0/0/0`, `038096c04fc8fd28`):** exact-Q/integer verification.
