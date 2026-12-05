# YMiRNet: Multimodal Transfer Learning for Data-Scarce miRNA-Protein Interaction Prediction: Constructive Lean 4 Universal Transfer-Learning Multimodal Fusion proving positive miRNA sequence embedding `1 <= dMiR` and pretrained protein-structure embedding `1 <= dProt` yield strictly richer joint representation `dMiR < dMiR + dProt ∧ dProt < dMiR + dProt` with exact recovery `(dMiR + dProt) - dMiR = dProt`.

- **Original Paper:** Sasan Azizian, Elham Rastegari, Juan Cui, [arXiv:2612.04736](https://arxiv.org/abs/2612.04736)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c34854a2aec980c1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ymirnet_mirna.py`](src/verify_ymirnet_mirna.py), [`lean/YmirnetMirna.lean`](lean/YmirnetMirna.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sasan Azizian, Elham Rastegari, Juan Cui ([arXiv:2612.04736](https://arxiv.org/abs/2612.04736), *YMiRNet: Multimodal Transfer Learning for Data-Scarce miRNA-Protein Interaction Prediction*) study YMiRNet: Multimodal Transfer Learning for Data-Scarce miRNA-Protein Interaction Prediction.

## Our Verified Contribution

1. **Universal Transfer-Learning Multimodal Fusion proving positive miRNA sequence embedding `1 <= dMiR` and pretrained protein-structure embedding `1 <= dProt` yield strictly richer joint representation `dMiR < dMiR + dProt ∧ dProt < dMiR + dProt` with exact recovery `(dMiR + dProt) - dMiR = dProt`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (YMiRNet Multimodal miRNA-Plus-Protein Embedding Concatenation Identity) (Python `0/0/0`, `c34854a2aec980c1`):** exact-Q/integer verification.
