# How Much of a Weight-Space Edit's Gain Does an Inference Configuration Recover? A Preregistered Check on Qwen3.5-0.8B: Constructive Lean 4 Universal Edit-Gain Recovery Partition proving whenever inference tuning recovers `gInf <= gEdit` of a weight-space edit's gain, residual weight-only advantage `gEdit - gInf` vanishes if and only if recovery is complete (`gInf = gEdit`)

- **Original Paper:** Theodore O. Cochran, [arXiv:2612.05890](https://arxiv.org/abs/2612.05890)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2e654fdb56efe63f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wt_edit_inf_rec.py`](src/verify_wt_edit_inf_rec.py), [`lean/WtEditInfRec.lean`](lean/WtEditInfRec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Theodore O. Cochran ([arXiv:2612.05890](https://arxiv.org/abs/2612.05890), *How Much of a Weight-Space Edit's Gain Does an Inference Configuration Recover? A Preregistered Check on Qwen3.5-0.8B*) study How Much of a Weight-Space Edit's Gain Does an Inference Configuration Recover? A Preregistered Check on Qwen3.5-0.8B.

## Our Verified Contribution

1. **Universal Edit-Gain Recovery Partition proving whenever inference tuning recovers `gInf <= gEdit` of a weight-space edit's gain, residual weight-only advantage `gEdit - gInf` vanishes if and only if recovery is complete (`gInf = gEdit`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Weight-Space Edit vs Inference-Configuration Gain Recovery Decomposition) (Python `0/0/0`, `2e654fdb56efe63f`):** exact-Q/integer verification.
