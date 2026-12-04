# Sweep #4888 — Feasible by Construction, Wrong by Interpretation: A Reference Architecture for Operational Decision Systems with Learned Interpreters: Constructive Lean 4 Universal Feasibility-Interpretation Decomposition proving that partitioning `nTot = nFeas + nInfeas` and `nFeas = nSemOk + nSemErr` enforces `nSemOk + nSemErr + nInfeas = nTot ∧ nSemOk <= nTot` (`arXiv:2612.04764`)

- **Date (UTC):** 2026-12-04T18:59:07Z
- **Original author(s):** Spurthi Tallam, Hemanth Kumar Kolluru ([arXiv:2612.04764](https://arxiv.org/abs/2612.04764))
- **Contribution:** `contributions/2026-12-04_feas-constr-interp-lean` (#4742)
- **Verification:** Python `0/0/0` (`ee78f3bd6031f2b8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Feasibility-Interpretation Decomposition proving that partitioning `nTot = nFeas + nInfeas` and `nFeas = nSemOk + nSemErr` enforces `nSemOk + nSemErr + nInfeas = nTot ∧ nSemOk <= nTot` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Feasible-by-Construction Operational Decision Semantic Decomposition) (`0/0/0`):** exact arithmetic audit (`ee78f3bd6031f2b8`).
