# Transverse Shifts Driven by Geometric Orbital Torque in Altermagnets: Constructive Lean 4 Universal Transverse-Shift Partition proving total anomalous transverse reflection shift `sTot` decomposed into geometric orbital-torque contribution `1 <= sOrb` and conventional spin-orbit contribution `sSpin` (`sOrb + sSpin = sTot`) satisfies `sSpin < sTot` and `sTot - sOrb = sSpin`.

- **Original Paper:** Runze Li, Yugui Yao, Zhi-Ming Yu, [arXiv:2611.34665](https://arxiv.org/abs/2611.34665)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`26af08761756b5b4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_altermag_orb_ts.py`](src/verify_altermag_orb_ts.py), [`lean/AltermagOrbTs.lean`](lean/AltermagOrbTs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Runze Li, Yugui Yao, Zhi-Ming Yu ([arXiv:2611.34665](https://arxiv.org/abs/2611.34665), *Transverse Shifts Driven by Geometric Orbital Torque in Altermagnets*) study Transverse Shifts Driven by Geometric Orbital Torque in Altermagnets.

## Our Verified Contribution

1. **Universal Transverse-Shift Partition proving total anomalous transverse reflection shift `sTot` decomposed into geometric orbital-torque contribution `1 <= sOrb` and conventional spin-orbit contribution `sSpin` (`sOrb + sSpin = sTot`) satisfies `sSpin < sTot` and `sTot - sOrb = sSpin`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Altermagnet Wavepacket Transverse-Shift Orbital-Torque vs Spin-Torque Partition) (Python `0/0/0`, `26af08761756b5b4`):** exact-Q/integer verification.
