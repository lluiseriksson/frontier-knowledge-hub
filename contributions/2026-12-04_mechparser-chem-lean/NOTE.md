# MechParser: A Vision-Language Framework for Parsing Chemical Reaction Mechanism Diagrams: Constructive Lean 4 Universal Multi-Step Stoichiometric Atom Conservation proving two consecutive elementary reaction arrows conserving atom counts `rC + rH + rO = iC + iH + iO` and `iC + iH + iO = pC + pH + pO` strictly conserve total atom count from reactants to products `rC + rH + rO = pC + pH + pO`

- **Original Paper:** Yufan Chen, Shing Hin Lu, Yujian Yuan, Ching Ting Leung, Hanyu Gao, [arXiv:2612.05340](https://arxiv.org/abs/2612.05340)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6ebded09672e2d6e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mechparser_chem.py`](src/verify_mechparser_chem.py), [`lean/MechparserChem.lean`](lean/MechparserChem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yufan Chen, Shing Hin Lu, Yujian Yuan, Ching Ting Leung, Hanyu Gao ([arXiv:2612.05340](https://arxiv.org/abs/2612.05340), *MechParser: A Vision-Language Framework for Parsing Chemical Reaction Mechanism Diagrams*) study MechParser: A Vision-Language Framework for Parsing Chemical Reaction Mechanism Diagrams.

## Our Verified Contribution

1. **Universal Multi-Step Stoichiometric Atom Conservation proving two consecutive elementary reaction arrows conserving atom counts `rC + rH + rO = iC + iH + iO` and `iC + iH + iO = pC + pH + pO` strictly conserve total atom count from reactants to products `rC + rH + rO = pC + pH + pO` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MechParser Chemical Reaction Mechanism Multi-Step Atom-Balance Transitivity) (Python `0/0/0`, `6ebded09672e2d6e`):** exact-Q/integer verification.
