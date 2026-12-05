# Gravitational form factors of pions in V-QCD: Constructive Lean 4 Universal Pion Momentum Sum Rule proving total V-QCD normalized gravitational form factor `aTot` split into holographic flavor-quark fraction `aQ` and bulk-dilaton gluon fraction `1 <= aG` (`aQ + aG = aTot`) satisfies `aQ < aTot` and `aTot - aQ = aG`.

- **Original Paper:** Antti Hippeläinen, Niko Jokela, Matti Järvinen, [arXiv:2611.35855](https://arxiv.org/abs/2611.35855)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`41b6ad498c7a36a1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vqcd_pion_gff.py`](src/verify_vqcd_pion_gff.py), [`lean/VqcdPionGff.lean`](lean/VqcdPionGff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Antti Hippeläinen, Niko Jokela, Matti Järvinen ([arXiv:2611.35855](https://arxiv.org/abs/2611.35855), *Gravitational form factors of pions in V-QCD*) study Gravitational form factors of pions in V-QCD.

## Our Verified Contribution

1. **Universal Pion Momentum Sum Rule proving total V-QCD normalized gravitational form factor `aTot` split into holographic flavor-quark fraction `aQ` and bulk-dilaton gluon fraction `1 <= aG` (`aQ + aG = aTot`) satisfies `aQ < aTot` and `aTot - aQ = aG`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (V-QCD Holographic Pion Gravitational Form-Factor Quark-Plus-Glue Sum Rule) (Python `0/0/0`, `41b6ad498c7a36a1`):** exact-Q/integer verification.
