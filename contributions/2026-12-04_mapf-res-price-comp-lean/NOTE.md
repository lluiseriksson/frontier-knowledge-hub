# Adaptive Resource Pricing for Multi-Agent Path Finding via Space-Time Resource Competition: Constructive Lean 4 Universal congestion-pricing monotonicity proving raising space-time unit price (`pLow < pHigh`) on any path traversing `1 <= k` contended cells strictly increases penalized path cost (`c0 + k * pLow < c0 + k * pHigh`)

- **Original Paper:** Yuxuan Wang, Zhouxing Su, Mao Luo, Ye Gao, Zhipeng Lv, [arXiv:2612.01756](https://arxiv.org/abs/2612.01756)
- **Date (UTC):** 2026-12-04T09:44:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cde5c7a3b325491d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mapf_res_price_comp.py`](src/verify_mapf_res_price_comp.py), [`lean/MapfResPriceComp.lean`](lean/MapfResPriceComp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuxuan Wang, Zhouxing Su, Mao Luo, Ye Gao, Zhipeng Lv ([arXiv:2612.01756](https://arxiv.org/abs/2612.01756), *Adaptive Resource Pricing for Multi-Agent Path Finding via Space-Time Resource Competition*) study Adaptive Resource Pricing for Multi-Agent Path Finding via Space-Time Resource Competition.

## Our Verified Contribution

1. **Universal congestion-pricing monotonicity proving raising space-time unit price (`pLow < pHigh`) on any path traversing `1 <= k` contended cells strictly increases penalized path cost (`c0 + k * pLow < c0 + k * pHigh`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MAPF Space-Time Adaptive Resource-Pricing Penalty Monotonicity) (Python `0/0/0`, `cde5c7a3b325491d`):** exact-Q/integer verification.
