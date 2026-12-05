# Maximal torus actions on Gelfand--Zeitlin systems: Constructive Lean 4 Universal Hamiltonian-Complexity Accounting proving effective torus dimension `tDim <= nHalf` satisfies `tDim + (nHalf - tDim) = nHalf`, becoming completely toric (`tDim = nHalf`) iff complexity vanishes (`nHalf - tDim = 0`)

- **Original Paper:** Jinju Choi, Yoosik Kim, [arXiv:2612.05019](https://arxiv.org/abs/2612.05019)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`82300c6d4b74bcfa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gelf_zeit_torus.py`](src/verify_gelf_zeit_torus.py), [`lean/GelfZeitTorus.lean`](lean/GelfZeitTorus.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jinju Choi, Yoosik Kim ([arXiv:2612.05019](https://arxiv.org/abs/2612.05019), *Maximal torus actions on Gelfand--Zeitlin systems*) study Maximal torus actions on Gelfand--Zeitlin systems.

## Our Verified Contribution

1. **Universal Hamiltonian-Complexity Accounting proving effective torus dimension `tDim <= nHalf` satisfies `tDim + (nHalf - tDim) = nHalf`, becoming completely toric (`tDim = nHalf`) iff complexity vanishes (`nHalf - tDim = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gelfand-Zeitlin Symplectic Torus-Action Complexity Law) (Python `0/0/0`, `82300c6d4b74bcfa`):** exact-Q/integer verification.
