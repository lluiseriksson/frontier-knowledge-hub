# Spike-SFT: Selective Parameter Enhancement and Fusion for Efficient Spiking Neural Networks: Constructive Lean 4 Universal SNN parameter-fusion dominance proving folding `1 <= pEnh` selectively enhanced weights back into the base spiking layer strictly reduces inference parameter count relative to unfused side-branches (`pBase < pBase + pEnh`)

- **Original Paper:** Xiubo Liang, Jinxing Han, Hongyi Duan, Zhenxing Li, Yuke Li, Haoqi Zhu, [arXiv:2612.01617](https://arxiv.org/abs/2612.01617)
- **Date (UTC):** 2026-12-04T09:45:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2200cd6d2ce5498a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spikesft_param_fuse.py`](src/verify_spikesft_param_fuse.py), [`lean/SpikesftParamFuse.lean`](lean/SpikesftParamFuse.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiubo Liang, Jinxing Han, Hongyi Duan, Zhenxing Li, Yuke Li, Haoqi Zhu ([arXiv:2612.01617](https://arxiv.org/abs/2612.01617), *Spike-SFT: Selective Parameter Enhancement and Fusion for Efficient Spiking Neural Networks*) study Spike-SFT: Selective Parameter Enhancement and Fusion for Efficient Spiking Neural Networks.

## Our Verified Contribution

1. **Universal SNN parameter-fusion dominance proving folding `1 <= pEnh` selectively enhanced weights back into the base spiking layer strictly reduces inference parameter count relative to unfused side-branches (`pBase < pBase + pEnh`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spike-SFT Parameter-Fusion Inference Overhead Elimination) (Python `0/0/0`, `2200cd6d2ce5498a`):** exact-Q/integer verification.
