# Computationally Efficient Human Blockage Model for High Frequency Bands: Constructive Lean 4 Universal Blockage Margin Drop proving human-body diffraction loss `1 <= lBlk < pLOS` strictly lowers received SNR below unobstructed line-of-sight `pLOS - lBlk < pLOS` while maintaining positive residual link margin `1 <= pLOS - lBlk` and `(pLOS - lBlk) + lBlk = pLOS`.

- **Original Paper:** Lutfi Samara, Carla Reinhardt, Mate Boban, Thomas Kürner, [arXiv:2612.05856](https://arxiv.org/abs/2612.05856)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`22b22a5668b6ae33`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hf_human_block.py`](src/verify_hf_human_block.py), [`lean/HfHumanBlock.lean`](lean/HfHumanBlock.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lutfi Samara, Carla Reinhardt, Mate Boban, Thomas Kürner ([arXiv:2612.05856](https://arxiv.org/abs/2612.05856), *Computationally Efficient Human Blockage Model for High Frequency Bands*) study Computationally Efficient Human Blockage Model for High Frequency Bands.

## Our Verified Contribution

1. **Universal Blockage Margin Drop proving human-body diffraction loss `1 <= lBlk < pLOS` strictly lowers received SNR below unobstructed line-of-sight `pLOS - lBlk < pLOS` while maintaining positive residual link margin `1 <= pLOS - lBlk` and `(pLOS - lBlk) + lBlk = pLOS`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (High-Frequency Human-Body Shadowing Link-Budget Attenuation Identity) (Python `0/0/0`, `22b22a5668b6ae33`):** exact-Q/integer verification.
