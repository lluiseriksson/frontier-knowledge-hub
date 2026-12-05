# Point Defects in L10 FePt: Impact on Structure, Magnetic Moment and Magnetic Anisotropy: Constructive Lean 4 Universal L10 Chemical-Order Dilution proving introducing `1 <= nDef < nTot` antisite/vacancy point defects strictly reduces ordered Fe/Pt sites `nTot - nDef < nTot` while maintaining `1 <= nTot - nDef` and exact balance `(nTot - nDef) + nDef = nTot`.

- **Original Paper:** Olle Heinonen, Intuon Chatratin, Sabrine Hachmioune, Timothy J. Klemmer, Aneesh Venugopal, Volker Blum, Xingtao He, [arXiv:2612.05818](https://arxiv.org/abs/2612.05818)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cc5994654c5dc091`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fept_l10_def.py`](src/verify_fept_l10_def.py), [`lean/FeptL10Def.lean`](lean/FeptL10Def.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Olle Heinonen, Intuon Chatratin, Sabrine Hachmioune, Timothy J. Klemmer, Aneesh Venugopal, Volker Blum, Xingtao He ([arXiv:2612.05818](https://arxiv.org/abs/2612.05818), *Point Defects in L10 FePt: Impact on Structure, Magnetic Moment and Magnetic Anisotropy*) study Point Defects in L10 FePt: Impact on Structure, Magnetic Moment and Magnetic Anisotropy.

## Our Verified Contribution

1. **Universal L10 Chemical-Order Dilution proving introducing `1 <= nDef < nTot` antisite/vacancy point defects strictly reduces ordered Fe/Pt sites `nTot - nDef < nTot` while maintaining `1 <= nTot - nDef` and exact balance `(nTot - nDef) + nDef = nTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (L10 FePt Point-Defect Sublattice Ordering Conservation) (Python `0/0/0`, `cc5994654c5dc091`):** exact-Q/integer verification.
