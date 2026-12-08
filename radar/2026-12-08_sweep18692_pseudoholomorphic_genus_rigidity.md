# Sweep #18692 — Two-Sided Homological Genus Interval & Sub-Unity Defect Rigidity (`arXiv:2612.09782`, Cycle #1575)

- **Date:** 2026-12-08
- **Paper:** *Genus localization and geometric rigidity of pseudoholomorphic curves*, `arXiv:2612.09782` (`Symplectic Geometry, Almost Kahler Manifolds & BPS Invariants (math.SG, math.DG)`)
- **Contribution:** [#17425 — `contributions/2026-12-08_pseudoholomorphic_genus_rigidity/NOTE.md`](../contributions/2026-12-08_pseudoholomorphic_genus_rigidity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18722` | **Lemma ID:** `LEM-2026-12-08-333316934`
- **Verification:** **CLEAN PASS** — python -W error verify_pseudoholomorphic_genus_rigidity.py -> CHECKS=8042/8042, OVERALL: ALL PASS; lean -DwarningAsError=true PseudoholomorphicGenusRigidity.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `b1808eb49cca2b110c91382894925e1a3949e8efa80aac012d09eaef34c1d5b2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact verification of Theorem B homological defect decomposition delta_A = 2*(U_gamma - L_beta) = 2*s_gamma + 2*S(u) + B(u) + D_beta across 8042 rational configurations
Exact rigidity threshold verification proving delta_A < 2 forces branch order B(u) = 0, singularity charge S(u) = 0, embeddedness, and unique integer genus in [L_beta, U_gamma]
Exact verification of multiplicity branch penalty b_p*(b_p + 1)/2 evenness and cleared genus-bounds identity (q + 2 - 2*l) + (2 - b) + (2*l + b) = q + 4 for Calabi-Yau 3-folds
