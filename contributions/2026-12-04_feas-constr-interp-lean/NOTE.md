# Feasible by Construction, Wrong by Interpretation: A Reference Architecture for Operational Decision Systems with Learned Interpreters: Constructive Lean 4 Universal Feasibility-Interpretation Decomposition proving that partitioning `nTot = nFeas + nInfeas` and `nFeas = nSemOk + nSemErr` enforces `nSemOk + nSemErr + nInfeas = nTot ∧ nSemOk <= nTot`

- **Original Paper:** Spurthi Tallam, Hemanth Kumar Kolluru, [arXiv:2612.04764](https://arxiv.org/abs/2612.04764)
- **Date (UTC):** 2026-12-04T18:59:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ee78f3bd6031f2b8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_feas_constr_interp.py`](src/verify_feas_constr_interp.py), [`lean/FeasConstrInterp.lean`](lean/FeasConstrInterp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Spurthi Tallam, Hemanth Kumar Kolluru ([arXiv:2612.04764](https://arxiv.org/abs/2612.04764), *Feasible by Construction, Wrong by Interpretation: A Reference Architecture for Operational Decision Systems with Learned Interpreters*) study Feasible by Construction, Wrong by Interpretation: A Reference Architecture for Operational Decision Systems with Learned Interpreters.

## Our Verified Contribution

1. **Universal Feasibility-Interpretation Decomposition proving that partitioning `nTot = nFeas + nInfeas` and `nFeas = nSemOk + nSemErr` enforces `nSemOk + nSemErr + nInfeas = nTot ∧ nSemOk <= nTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Feasible-by-Construction Operational Decision Semantic Decomposition) (Python `0/0/0`, `ee78f3bd6031f2b8`):** exact-Q/integer verification.
