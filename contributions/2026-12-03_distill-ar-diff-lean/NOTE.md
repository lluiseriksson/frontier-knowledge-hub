# Distilling Language Knowledge Across Generative Processes: Constructive Lean 4 Universal decoding-step dominance proving a distilled diffusion LM requiring `sDiff < sAr` refinement steps strictly cuts total forward evaluations across `1 <= B` sequences (`B * sDiff < B * sAr`)

- **Original Paper:** Yangtian Zhang, Yizhe Zhang, Hanqing Zeng, Yuxin Xiao, David van Dijk, Rex Ying, [arXiv:2612.03006](https://arxiv.org/abs/2612.03006)
- **Date (UTC):** 2026-12-04T04:51:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ee2a9f2342665243`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_distill_ar_diff.py`](src/verify_distill_ar_diff.py), [`lean/DistillArDiff.lean`](lean/DistillArDiff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yangtian Zhang, Yizhe Zhang, Hanqing Zeng, Yuxin Xiao, David van Dijk, Rex Ying ([arXiv:2612.03006](https://arxiv.org/abs/2612.03006), *Distilling Language Knowledge Across Generative Processes*) study Distilling Language Knowledge Across Generative Processes.

## Our Verified Contribution

1. **Universal decoding-step dominance proving a distilled diffusion LM requiring `sDiff < sAr` refinement steps strictly cuts total forward evaluations across `1 <= B` sequences (`B * sDiff < B * sAr`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AR-to-Diffusion Distillation Parallel Decoding Step Dominance) (Python `0/0/0`, `ee2a9f2342665243`):** exact-Q/integer verification.
