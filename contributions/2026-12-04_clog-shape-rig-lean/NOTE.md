# Shape and friction govern clogging through local rigidity: Constructive Lean 4 Universal Local-Rigidity Partition proving orifice-zone particles `nTot` split into friction-stabilized rigid clogging arch `1 <= nRig` and unjammed mobile grains `nFlw` (`nRig + nFlw = nTot`) satisfies `nFlw < nTot` and `nTot - nRig = nFlw`.

- **Original Paper:** Jules Tampier, Philippe Bourrianne, Anke Lindner et al., [arXiv:2611.36606](https://arxiv.org/abs/2611.36606)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6259dc3f23e45c49`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_clog_shape_rig.py`](src/verify_clog_shape_rig.py), [`lean/ClogShapeRig.lean`](lean/ClogShapeRig.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jules Tampier, Philippe Bourrianne, Anke Lindner et al. ([arXiv:2611.36606](https://arxiv.org/abs/2611.36606), *Shape and friction govern clogging through local rigidity*) study Shape and friction govern clogging through local rigidity.

## Our Verified Contribution

1. **Universal Local-Rigidity Partition proving orifice-zone particles `nTot` split into friction-stabilized rigid clogging arch `1 <= nRig` and unjammed mobile grains `nFlw` (`nRig + nFlw = nTot`) satisfies `nFlw < nTot` and `nTot - nRig = nFlw`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Granular-Orifice Clogging Rigid-Arch vs Flowing-Particle Partition) (Python `0/0/0`, `6259dc3f23e45c49`):** exact-Q/integer verification.
