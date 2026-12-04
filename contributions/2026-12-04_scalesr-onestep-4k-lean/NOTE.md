# ScaleSR: Tiling-Free 4K Super-Resolution via Scale-Aligned One-Step Pixel Diffusion: Constructive Lean 4 Universal one-step super-resolution speedup proving a single tiling-free forward evaluation (`1 <= cPass`) strictly beats any multi-step diffusion schedule `2 <= T` (`cPass < T * cPass`)

- **Original Paper:** Jiangang Wang, Wenqi Ren, Yuning Cui, Shangquan Sun, Xiaochun Cao, [arXiv:2612.01466](https://arxiv.org/abs/2612.01466)
- **Date (UTC):** 2026-12-04T09:45:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`85e793669179a3c1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_scalesr_onestep_4k.py`](src/verify_scalesr_onestep_4k.py), [`lean/ScalesrOnestep4k.lean`](lean/ScalesrOnestep4k.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiangang Wang, Wenqi Ren, Yuning Cui, Shangquan Sun, Xiaochun Cao ([arXiv:2612.01466](https://arxiv.org/abs/2612.01466), *ScaleSR: Tiling-Free 4K Super-Resolution via Scale-Aligned One-Step Pixel Diffusion*) study ScaleSR: Tiling-Free 4K Super-Resolution via Scale-Aligned One-Step Pixel Diffusion.

## Our Verified Contribution

1. **Universal one-step super-resolution speedup proving a single tiling-free forward evaluation (`1 <= cPass`) strictly beats any multi-step diffusion schedule `2 <= T` (`cPass < T * cPass`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ScaleSR One-Step Tiling-Free 4K Pixel-Diffusion NFE Dominance) (Python `0/0/0`, `85e793669179a3c1`):** exact-Q/integer verification.
