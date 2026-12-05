# Sweep #6620 — Computationally Efficient Human Blockage Model for High Frequency Bands: Constructive Lean 4 Universal Blockage Margin Drop proving human-body diffraction loss `1 <= lBlk < pLOS` strictly lowers received SNR below unobstructed line-of-sight `pLOS - lBlk < pLOS` while maintaining positive residual link margin `1 <= pLOS - lBlk` and `(pLOS - lBlk) + lBlk = pLOS`. (`arXiv:2612.05856`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Lutfi Samara, Carla Reinhardt, Mate Boban, Thomas Kürner ([arXiv:2612.05856](https://arxiv.org/abs/2612.05856))
- **Contribution:** `contributions/2026-12-04_hf-human-block-lean` (#6359)
- **Verification:** Python `0/0/0` (`22b22a5668b6ae33`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Blockage Margin Drop proving human-body diffraction loss `1 <= lBlk < pLOS` strictly lowers received SNR below unobstructed line-of-sight `pLOS - lBlk < pLOS` while maintaining positive residual link margin `1 <= pLOS - lBlk` and `(pLOS - lBlk) + lBlk = pLOS`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (High-Frequency Human-Body Shadowing Link-Budget Attenuation Identity) (`0/0/0`):** exact arithmetic audit (`22b22a5668b6ae33`).
