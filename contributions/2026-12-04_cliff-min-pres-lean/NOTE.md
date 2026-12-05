# Minimum Presentations of Real and Complex Clifford Operators: Constructive Lean 4 Universal Presentation Minimality Split proving a real Clifford presentation using `1 <= gReal < gCpx` generators strictly saves `1 <= gCpx - gReal ∧ gCpx - gReal < gCpx` generators below the complex presentation with exact sum `gReal + (gCpx - gReal) = gCpx`.

- **Original Paper:** Justin Makary, [arXiv:2612.04550](https://arxiv.org/abs/2612.04550)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ee9797d8016bedfb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cliff_min_pres.py`](src/verify_cliff_min_pres.py), [`lean/CliffMinPres.lean`](lean/CliffMinPres.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Justin Makary ([arXiv:2612.04550](https://arxiv.org/abs/2612.04550), *Minimum Presentations of Real and Complex Clifford Operators*) study Minimum Presentations of Real and Complex Clifford Operators.

## Our Verified Contribution

1. **Universal Presentation Minimality Split proving a real Clifford presentation using `1 <= gReal < gCpx` generators strictly saves `1 <= gCpx - gReal ∧ gCpx - gReal < gCpx` generators below the complex presentation with exact sum `gReal + (gCpx - gReal) = gCpx`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Real vs Complex Clifford Group Minimum Generator-Presentation Gap) (Python `0/0/0`, `ee9797d8016bedfb`):** exact-Q/integer verification.
