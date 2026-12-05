# Notes on stress tensor correlators in AdS$_3$/CFT$_2$ and Flat$_3$/CCFT$_2$: Constructive Lean 4 Universal Gravitational-Anomaly Cancellation proving equal left/right Virasoro central charges `cL = cR` (`1 <= cL`) imply vanishing gravitational anomaly `cL - cR = 0` and even total central charge `cL + cR = 2 * cL` (`(cL + cR) % 2 = 0`).

- **Original Paper:** Boyang Yu, [arXiv:2612.05527](https://arxiv.org/abs/2612.05527)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d740bd714a6fe0bf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ads3_flat3_tmn.py`](src/verify_ads3_flat3_tmn.py), [`lean/Ads3Flat3Tmn.lean`](lean/Ads3Flat3Tmn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Boyang Yu ([arXiv:2612.05527](https://arxiv.org/abs/2612.05527), *Notes on stress tensor correlators in AdS$_3$/CFT$_2$ and Flat$_3$/CCFT$_2$*) study Notes on stress tensor correlators in AdS$_3$/CFT$_2$ and Flat$_3$/CCFT$_2$.

## Our Verified Contribution

1. **Universal Gravitational-Anomaly Cancellation proving equal left/right Virasoro central charges `cL = cR` (`1 <= cL`) imply vanishing gravitational anomaly `cL - cR = 0` and even total central charge `cL + cR = 2 * cL` (`(cL + cR) % 2 = 0`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AdS3/CFT2 Parity-Symmetric Holomorphic & Anti-Holomorphic Central Charge Identity) (Python `0/0/0`, `d740bd714a6fe0bf`):** exact-Q/integer verification.
