# Sweep #6641 — YMiRNet: Multimodal Transfer Learning for Data-Scarce miRNA-Protein Interaction Prediction: Constructive Lean 4 Universal Transfer-Learning Multimodal Fusion proving positive miRNA sequence embedding `1 <= dMiR` and pretrained protein-structure embedding `1 <= dProt` yield strictly richer joint representation `dMiR < dMiR + dProt ∧ dProt < dMiR + dProt` with exact recovery `(dMiR + dProt) - dMiR = dProt`. (`arXiv:2612.04736`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Sasan Azizian, Elham Rastegari, Juan Cui ([arXiv:2612.04736](https://arxiv.org/abs/2612.04736))
- **Contribution:** `contributions/2026-12-04_ymirnet-mirna-lean` (#6380)
- **Verification:** Python `0/0/0` (`c34854a2aec980c1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Transfer-Learning Multimodal Fusion proving positive miRNA sequence embedding `1 <= dMiR` and pretrained protein-structure embedding `1 <= dProt` yield strictly richer joint representation `dMiR < dMiR + dProt ∧ dProt < dMiR + dProt` with exact recovery `(dMiR + dProt) - dMiR = dProt`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (YMiRNet Multimodal miRNA-Plus-Protein Embedding Concatenation Identity) (`0/0/0`):** exact arithmetic audit (`c34854a2aec980c1`).
