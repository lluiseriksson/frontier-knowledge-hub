# Sweep #15283 — Deformation Maps for Lie-Yamaguti Algebras (`arXiv:2605.25576`, Cycle #1281)

- **Date:** 2026-12-07
- **Paper:** *Factorizations, classifying complements problem and deformation maps for Lie-Yamaguti algebras*, `arXiv:2605.25576` (`math.RA`)
- **Contribution:** [#14285 — `contributions/2026-12-07_das_lie_yamaguti_deformation_maps/NOTE.md`](../contributions/2026-12-07_das_lie_yamaguti_deformation_maps/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15313` | **Lemma ID:** `LEM-2026-12-07-333316640`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`1291/1291` exact-Q checks, SHA-256 `342e3907...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `342e3907`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked all 4 LYA axioms and 5 representation identities over Q across 2D affine LYA, 3D left Leibniz LYA, Lie triple systems, and adjoint representations.
Constructed and verified two relative Rota-Baxter operators R on the affine adjoint rep along with induced LYA h_R and induced representation (psi_R, nu_R).
Formalized 20 zero-axiom Lean 4.36.0 theorems for Leibniz/affine LYA identities, exact defor-1/defor-2 identities, and nontrivial induced ternary brackets.
