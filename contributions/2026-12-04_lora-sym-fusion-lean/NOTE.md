# Exploiting Symmetry in Low-Rank Decomposition for LoRA Fusion: Constructive Lean 4 Universal Rank-1 Gauge-Symmetry Identity proving that over `Int`, inserting any sign gauge `s` (`s * s = 1`) into a low-rank LoRA product leaves the fused weight update invariant `(b * s) * (s * a) = b * a`

- **Original Paper:** Zaiyi Zheng, Binchi Zhang, Liang Wu, Jundong Li, [arXiv:2612.05001](https://arxiv.org/abs/2612.05001)
- **Date (UTC):** 2026-12-04T18:59:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`638db3dead284ed3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lora_sym_fusion.py`](src/verify_lora_sym_fusion.py), [`lean/LoraSymFusion.lean`](lean/LoraSymFusion.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zaiyi Zheng, Binchi Zhang, Liang Wu, Jundong Li ([arXiv:2612.05001](https://arxiv.org/abs/2612.05001), *Exploiting Symmetry in Low-Rank Decomposition for LoRA Fusion*) study Exploiting Symmetry in Low-Rank Decomposition for LoRA Fusion.

## Our Verified Contribution

1. **Universal Rank-1 Gauge-Symmetry Identity proving that over `Int`, inserting any sign gauge `s` (`s * s = 1`) into a low-rank LoRA product leaves the fused weight update invariant `(b * s) * (s * a) = b * a` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LoRA Low-Rank Factorization Multiplicative Gauge-Symmetry Invariance) (Python `0/0/0`, `638db3dead284ed3`):** exact-Q/integer verification.
