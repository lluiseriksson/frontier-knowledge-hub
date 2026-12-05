# Emergent Chern metal in strongly correlated moiré bilayers: Constructive Lean 4 Universal Chern-Metal Transport Split proving total conductivity norm `sTot` decomposed into anomalous Berry-curvature Hall conductivity `1 <= sHall` and Fermi-surface longitudinal conductivity `sLong` (`sHall + sLong = sTot`) satisfies `sLong < sTot` and `sTot - sHall = sLong`.

- **Original Paper:** Kaushal Kumar Kesharpu, Evgenii A. Kochetov, [arXiv:2611.34780](https://arxiv.org/abs/2611.34780)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9fe6a82b98f06ade`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_moire_chern_met.py`](src/verify_moire_chern_met.py), [`lean/MoireChernMet.lean`](lean/MoireChernMet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kaushal Kumar Kesharpu, Evgenii A. Kochetov ([arXiv:2611.34780](https://arxiv.org/abs/2611.34780), *Emergent Chern metal in strongly correlated moiré bilayers*) study Emergent Chern metal in strongly correlated moiré bilayers.

## Our Verified Contribution

1. **Universal Chern-Metal Transport Split proving total conductivity norm `sTot` decomposed into anomalous Berry-curvature Hall conductivity `1 <= sHall` and Fermi-surface longitudinal conductivity `sLong` (`sHall + sLong = sTot`) satisfies `sLong < sTot` and `sTot - sHall = sLong`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Strongly Correlated Moire Emergent Chern-Metal Hall-vs-Longitudinal Conductivity Split) (Python `0/0/0`, `9fe6a82b98f06ade`):** exact-Q/integer verification.
