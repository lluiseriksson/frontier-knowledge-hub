# Transfer of quantum information in teleportation: Constructive Lean 4 Universal Split Conservation proving pre-shared Bell amplitude channel `nQ` and two-bit classical correction channel `1 <= nCl` (`nQ + nCl = nTot`) satisfies `nQ < nTot` and `nTot - nQ = nCl`

- **Original Paper:** Lev Vaidman, [arXiv:2611.40696](https://arxiv.org/abs/2611.40696)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7c774201c37ebb8d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qtele_info_xfer.py`](src/verify_qtele_info_xfer.py), [`lean/QteleInfoXfer.lean`](lean/QteleInfoXfer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lev Vaidman ([arXiv:2611.40696](https://arxiv.org/abs/2611.40696), *Transfer of quantum information in teleportation*) study Transfer of quantum information in teleportation.

## Our Verified Contribution

1. **Universal Split Conservation proving pre-shared Bell amplitude channel `nQ` and two-bit classical correction channel `1 <= nCl` (`nQ + nCl = nTot`) satisfies `nQ < nTot` and `nTot - nQ = nCl` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum Teleportation Local-Pair vs Classical-Channel Bit Split) (Python `0/0/0`, `7c774201c37ebb8d`):** exact-Q/integer verification.
