# Frozen Vision-Language Models for Low-SWaP Spacecraft Inspection: Constructive Lean 4 Universal spacecraft SWaP budget conservation proving bus power `pb` plus frozen-VLM payload `pv` within power cap `pb + pv <= B` preserves exact positive reserve `B - (pb + pv)` summing back to `B`

- **Original Paper:** Nicholas A. Welsh, Lennon J. Shikhman, Ryan T. White, [arXiv:2612.02787](https://arxiv.org/abs/2612.02787)
- **Date (UTC):** 2026-12-04T02:34:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c567d6c2c0b60005`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lowswap_sam3_space.py`](src/verify_lowswap_sam3_space.py), [`lean/LowswapSam3Space.lean`](lean/LowswapSam3Space.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nicholas A. Welsh, Lennon J. Shikhman, Ryan T. White ([arXiv:2612.02787](https://arxiv.org/abs/2612.02787), *Frozen Vision-Language Models for Low-SWaP Spacecraft Inspection*) study Frozen Vision-Language Models for Low-SWaP Spacecraft Inspection.

## Our Verified Contribution

1. **Universal spacecraft SWaP budget conservation proving bus power `pb` plus frozen-VLM payload `pv` within power cap `pb + pv <= B` preserves exact positive reserve `B - (pb + pv)` summing back to `B` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Low-SWaP Spacecraft Frozen-VLM Onboard Power-Envelope Margin Theorem) (Python `0/0/0`, `c567d6c2c0b60005`):** exact-Q/integer verification.
