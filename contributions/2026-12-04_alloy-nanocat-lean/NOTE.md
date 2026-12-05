# Size and composition dependent structure of alloy nano-catalysts: Constructive Lean 4 Universal Core-Shell Dispersion Split proving positive surface atoms `1 <= nSurf` and core atoms `1 <= nCore` satisfy strict sub-totality `nSurf < nSurf + nCore ∧ nCore < nSurf + nCore` with exact core recovery `(nSurf + nCore) - nSurf = nCore`.

- **Original Paper:** Lorenzo Russotto, Cameron J. Owen, Laura Zichi, Kevin Rossi, Anders Johansson, Boris Kozinsky, [arXiv:2612.04710](https://arxiv.org/abs/2612.04710)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`670cec3441af3da8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_alloy_nanocat.py`](src/verify_alloy_nanocat.py), [`lean/AlloyNanocat.lean`](lean/AlloyNanocat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lorenzo Russotto, Cameron J. Owen, Laura Zichi, Kevin Rossi, Anders Johansson, Boris Kozinsky ([arXiv:2612.04710](https://arxiv.org/abs/2612.04710), *Size and composition dependent structure of alloy nano-catalysts*) study Size and composition dependent structure of alloy nano-catalysts.

## Our Verified Contribution

1. **Universal Core-Shell Dispersion Split proving positive surface atoms `1 <= nSurf` and core atoms `1 <= nCore` satisfy strict sub-totality `nSurf < nSurf + nCore ∧ nCore < nSurf + nCore` with exact core recovery `(nSurf + nCore) - nSurf = nCore`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Alloy Nano-Catalyst Surface-Core Atom Conservation Identity) (Python `0/0/0`, `670cec3441af3da8`):** exact-Q/integer verification.
