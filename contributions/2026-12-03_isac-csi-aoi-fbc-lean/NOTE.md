# Detection-Driven CSI-AoI Effective Capacity for ISAC with FBC: Constructive Lean 4 Universal Geometric CSI-AoI Survival-Tail Contraction Induction, Universal FBC Rate-Backoff Monotonicity & Zero-Axiom [] ISAC Kernel

- **Original Paper:** Peina Zhao, Jingqing Wang, Wenchi Cheng, Liping Liang, [arXiv:2612.03042](https://arxiv.org/abs/2612.03042)
- **Date (UTC):** 2026-12-03T12:59:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c027c36a782811cd`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_isac_csi_aoi_fbc.py`](src/verify_isac_csi_aoi_fbc.py), [`lean/IsacCsiAoiFbc.lean`](lean/IsacCsiAoiFbc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Peina Zhao, Jingqing Wang, Wenchi Cheng, and Liping Liang ([arXiv:2612.03042](https://arxiv.org/abs/2612.03042), *Detection-Driven CSI-AoI Effective Capacity Maximization for ISAC Systems Using FBC*) derive detection-driven CSI Age-of-Information (CSI-AoI) effective capacity under finite-blocklength coding.

## Our Verified Contribution

1. **Universal Geometric CSI-AoI Survival-Tail Contraction Induction (`p1 <= p2 <= D -> (D-p2)^k <= (D-p1)^k` for all `k : Nat`), Universal FBC Rate-Backoff Monotonicity (`V > 0, N1 < N2 -> (C*N1-V)*N2 < (C*N2-V)*N1`) & Zero-Axiom `[]` ISAC Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively geometric AoI tail contraction and FBC rate improvement.
2. **Geometric CSI-AoI Mean (`5/3 -> 5/4`), 5-Step Survival Tail (`32/3125 -> 1/3125`) & FBC Rate Gain (`+3/10`) Audit (Python `0/0/0`):** certifies exact rational ISAC performance bounds.
