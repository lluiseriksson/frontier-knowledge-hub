# From symmetry-preserving spin fluctuations to altermagnetism-breaking magnetic order: Constructive Lean 4 Universal compensated-magnetism criterion proving two sublattice moments `mA, mB : Int` yield zero macroscopic magnetization (`mA + mB = 0`) IFF they are exact antiparallel opposites (`mB = -mA`), while preserving doubled Neel contrast `mA - (-mA) = 2 * mA`

- **Original Paper:** Evgeny A. Stepanov, [arXiv:2612.01456](https://arxiv.org/abs/2612.01456)
- **Date (UTC):** 2026-12-04T07:17:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e904fe17580cf7fe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_altermag_spin.py`](src/verify_altermag_spin.py), [`lean/AltermagSpin.lean`](lean/AltermagSpin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Evgeny A. Stepanov ([arXiv:2612.01456](https://arxiv.org/abs/2612.01456), *From symmetry-preserving spin fluctuations to altermagnetism-breaking magnetic order*) study From symmetry-preserving spin fluctuations to altermagnetism-breaking magnetic order.

## Our Verified Contribution

1. **Universal compensated-magnetism criterion proving two sublattice moments `mA, mB : Int` yield zero macroscopic magnetization (`mA + mB = 0`) IFF they are exact antiparallel opposites (`mB = -mA`), while preserving doubled Neel contrast `mA - (-mA) = 2 * mA` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Altermagnetic Compensated-Sublattice Zero-Net-Magnetization Equivalence) (Python `0/0/0`, `e904fe17580cf7fe`):** exact-Q/integer verification.
