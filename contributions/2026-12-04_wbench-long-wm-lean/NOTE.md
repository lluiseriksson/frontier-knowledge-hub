# WBench-Long: Benchmarking Interactive World Models from Minute to Hour: Constructive Lean 4 Universal Minute-to-Hour Frame-Scaling Bound proving scaling interactive rollout duration `m1 <= m2` minutes at positive frame rate `fps >= 1` strictly preserves frame-horizon ordering `m1 * (60 * fps) <= m2 * (60 * fps)` and `60 * (60 * fps) = 3600 * fps`

- **Original Paper:** Kaining Ying, Hengrui Hu, Siyu Ren, Fengjiao Chen, Xuezhi Cao, Henghui Ding, [arXiv:2612.05396](https://arxiv.org/abs/2612.05396)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1900e18ce17cf3bf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wbench_long_wm.py`](src/verify_wbench_long_wm.py), [`lean/WbenchLongWm.lean`](lean/WbenchLongWm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kaining Ying, Hengrui Hu, Siyu Ren, Fengjiao Chen, Xuezhi Cao, Henghui Ding ([arXiv:2612.05396](https://arxiv.org/abs/2612.05396), *WBench-Long: Benchmarking Interactive World Models from Minute to Hour*) study WBench-Long: Benchmarking Interactive World Models from Minute to Hour.

## Our Verified Contribution

1. **Universal Minute-to-Hour Frame-Scaling Bound proving scaling interactive rollout duration `m1 <= m2` minutes at positive frame rate `fps >= 1` strictly preserves frame-horizon ordering `m1 * (60 * fps) <= m2 * (60 * fps)` and `60 * (60 * fps) = 3600 * fps` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (WBench-Long Minute-to-Hour Interactive World-Model Horizon Scaling Identity) (Python `0/0/0`, `1900e18ce17cf3bf`):** exact-Q/integer verification.
