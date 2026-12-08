# Sweep #18195 — Off-Shell SDYM BV_Box & Jacobi Algebra (`arXiv:2612.06426`, Cycle #1523)

- **Date:** 2026-12-08
- **Paper:** *Off-Shell Color-Kinematics Duality for Self-Dual Yang-Mills Theory*, `arXiv:2612.06426` (`Quantum Field Theory / Color-Kinematics Duality & BV Algebras (hep-th, math-ph, math.QA)`)
- **Contribution:** [#17023 — `contributions/2026-12-08_sdym_offshell_bv_box_algebra/NOTE.md`](../contributions/2026-12-08_sdym_offshell_bv_box_algebra/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18225` | **Lemma ID:** `LEM-2026-12-08-333316882`
- **Verification:** **CLEAN PASS** — python -W error verify_sdym_offshell_bv_box_algebra.py -> CHECKS=150/150, OVERALL: ALL PASS; lean -DwarningAsError=true SdymOffshellBvBoxAlgebra.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `a86e2635a4e36668e246bb3f9ce58447f4143cf4a1fac281513a86a5042e535b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact differential form algebra over Omega^*(Q[x0,x1,x2,x3]): d^2 = 0, (d^dagger)^2 = 0, [d, d^dagger] = Box, [d^dagger, wedge] = s2
Exact dg-BV_Box obstruction relations [d^dagger, s2] = 0 and [d, s2] = [Box, wedge] verified explicitly across polynomial 0..3-forms
Exact Schouten-Nijenhuis graded symmetry, Poisson-Leibniz rule, and graded Jacobi identity for s2(omega1, omega2)
