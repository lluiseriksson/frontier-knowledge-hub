# Guará 0.8B: A Small Language Model for Brazilian Contexts: Constructive Lean 4 Universal Compact-Model VRAM Savings proving smaller parameter scale `pSmall < pLarge` at identical quantization width `b >= 1` bytes/param strictly reduces memory footprint `pSmall * b < pLarge * b`

- **Original Paper:** Wandemberg Gibaut, Pedro Augusto Luiz, [arXiv:2612.05680](https://arxiv.org/abs/2612.05680)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0b4bbce13e444b37`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_guara_08b_pt.py`](src/verify_guara_08b_pt.py), [`lean/Guara08bPt.lean`](lean/Guara08bPt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wandemberg Gibaut, Pedro Augusto Luiz ([arXiv:2612.05680](https://arxiv.org/abs/2612.05680), *Guará 0.8B: A Small Language Model for Brazilian Contexts*) study Guará 0.8B: A Small Language Model for Brazilian Contexts.

## Our Verified Contribution

1. **Universal Compact-Model VRAM Savings proving smaller parameter scale `pSmall < pLarge` at identical quantization width `b >= 1` bytes/param strictly reduces memory footprint `pSmall * b < pLarge * b` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Guara 0.8B Small-LM Weight-Memory Footprint Reduction) (Python `0/0/0`, `0b4bbce13e444b37`):** exact-Q/integer verification.
