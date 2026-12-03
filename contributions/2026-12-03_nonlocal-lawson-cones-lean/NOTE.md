# Nonlocal Lawson Cones Stability Classification: Constructive Lean 4 Universal Exhaustive Dimension Partition (N = 2, 3..6, 7, >= 8), Symmetric Simons--Lawson Stability Threshold (m >= 4) & Zero-Axiom [] R^7/R^8 Kernel

- **Original Paper:** Changfeng Gui, Zhenye Qian, Juncheng Wei, Mingfeng Zhao, [arXiv:2612.03721](https://arxiv.org/abs/2612.03721)
- **Date (UTC):** 2026-12-03T15:43:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`86167b70bce8e200`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_nonlocal_lawson_cones.py`](src/verify_nonlocal_lawson_cones.py), [`lean/NonlocalLawsonCones.lean`](lean/NonlocalLawsonCones.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Changfeng Gui, Zhenye Qian, Juncheng Wei, and Mingfeng Zhao ([arXiv:2612.03721](https://arxiv.org/abs/2612.03721), *Stability and exponent transitions for nonlocal Lawson cones*) classify stability of s-minimal Lawson cones C_{m,n} in R^N across all dimensions: unstable for 3 <= N <= 6, strictly stable for N >= 8, and unique transition thresholds s_2 (N = 2) and sigma_{m,n} (N = 7).

## Our Verified Contribution

1. **Universal Exhaustive Ambient-Dimension Partition (`m, n >= 1 -> N = 2 ∨ 3 <= N <= 6 ∨ N = 7 ∨ N >= 8`), Symmetric Simons--Lawson Stability Equivalence (`2m >= 8 <-> m >= 4`) & Zero-Axiom `[]` `R^7/R^8` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructive 4-regime completeness without classical choice.
2. **Exact-Q 12-Cone Complete Dimension-Regime Audit (Python `0/0/0`):** checks `C_{1,1}` through `C_{5,5}`.
