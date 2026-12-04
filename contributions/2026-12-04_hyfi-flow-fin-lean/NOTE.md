# HyFi-Flow: Dependency-Preserving Latent Generation for Hybrid Financial Data Synthesis: Constructive Lean 4 Universal Double-Entry Accounting Invariance proving any balanced synthetic record (`A = L + E`) subjected to debt flow `d` and equity flow `e` in `Int` preserves exact balance `(A + d + e) = (L + d) + (E + e)`

- **Original Paper:** Yayun Xu, Yongqing Zheng, Chunyan Miao, Yuliang Shi, Yuehan Su, Di Wang, [arXiv:2612.05829](https://arxiv.org/abs/2612.05829)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8a2ba14dd439aa8f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hyfi_flow_fin.py`](src/verify_hyfi_flow_fin.py), [`lean/HyfiFlowFin.lean`](lean/HyfiFlowFin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yayun Xu, Yongqing Zheng, Chunyan Miao, Yuliang Shi, Yuehan Su, Di Wang ([arXiv:2612.05829](https://arxiv.org/abs/2612.05829), *HyFi-Flow: Dependency-Preserving Latent Generation for Hybrid Financial Data Synthesis*) study HyFi-Flow: Dependency-Preserving Latent Generation for Hybrid Financial Data Synthesis.

## Our Verified Contribution

1. **Universal Double-Entry Accounting Invariance proving any balanced synthetic record (`A = L + E`) subjected to debt flow `d` and equity flow `e` in `Int` preserves exact balance `(A + d + e) = (L + d) + (E + e)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HyFi-Flow Hybrid Financial Balance-Sheet Double-Entry Conservation) (Python `0/0/0`, `8a2ba14dd439aa8f`):** exact-Q/integer verification.
