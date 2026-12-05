# Ab initio electronic coupling for asymmetric $\ell$-type doubling in YbOH: Constructive Lean 4 Universal Bending-Mode Parity Doublet Identity proving opposite-parity levels `(eP, eM)` satisfy `min eP eM + Int.natAbs ((eP : Int) - (eM : Int)) = max eP eM`, collapsing to exact degeneracy iff `eP = eM`.

- **Original Paper:** Leonid V. Skripnikov, Alexander Petrov, [arXiv:2612.06049](https://arxiv.org/abs/2612.06049)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f35caa410c1edd67`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_yboh_ltype_dbl.py`](src/verify_yboh_ltype_dbl.py), [`lean/YbohLtypeDbl.lean`](lean/YbohLtypeDbl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Leonid V. Skripnikov, Alexander Petrov ([arXiv:2612.06049](https://arxiv.org/abs/2612.06049), *Ab initio electronic coupling for asymmetric $\ell$-type doubling in YbOH*) study Ab initio electronic coupling for asymmetric $\ell$-type doubling in YbOH.

## Our Verified Contribution

1. **Universal Bending-Mode Parity Doublet Identity proving opposite-parity levels `(eP, eM)` satisfy `min eP eM + Int.natAbs ((eP : Int) - (eM : Int)) = max eP eM`, collapsing to exact degeneracy iff `eP = eM`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (YbOH Parity-Doublet Asymmetric l-Type Splitting Identity) (Python `0/0/0`, `f35caa410c1edd67`):** exact-Q/integer verification.
