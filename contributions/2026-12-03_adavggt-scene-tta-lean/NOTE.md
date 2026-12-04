# AdaVGGT: Self-Supervised Test-Time Adaptation of VGGT: Constructive Lean 4 Universal cumulative-drift bound proving lowering per-frame geometric error from `ef` to `et <= ef` over a `T`-frame video reduces total accumulated scene drift by exact `T * (ef - et)`

- **Original Paper:** Yao Shan, Xingyu Chen, Yuliang Xiu, Naiyan Wang, [arXiv:2612.03732](https://arxiv.org/abs/2612.03732)
- **Date (UTC):** 2026-12-04T04:50:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b963f43f01568c81`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_adavggt_scene_tta.py`](src/verify_adavggt_scene_tta.py), [`lean/AdavggtSceneTta.lean`](lean/AdavggtSceneTta.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yao Shan, Xingyu Chen, Yuliang Xiu, Naiyan Wang ([arXiv:2612.03732](https://arxiv.org/abs/2612.03732), *AdaVGGT: Self-Supervised Test-Time Adaptation of VGGT*) study AdaVGGT: Self-Supervised Test-Time Adaptation of VGGT.

## Our Verified Contribution

1. **Universal cumulative-drift bound proving lowering per-frame geometric error from `ef` to `et <= ef` over a `T`-frame video reduces total accumulated scene drift by exact `T * (ef - et)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AdaVGGT Test-Time Adaptation Cumulative Long-Sequence Drift Reduction) (Python `0/0/0`, `b963f43f01568c81`):** exact-Q/integer verification.
