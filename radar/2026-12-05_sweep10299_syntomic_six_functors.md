# Sweep #10299 — Six-Functor Formalism & Poincare Duality for Solid Syntomification (`arXiv:2608.15744`, Cycle #747)

- **Date:** 2026-12-05
- **Paper:** *A six-functor formalism for syntomic cohomology*, `arXiv:2608.15744` (`Syntomic Cohomology, Analytic Stacks & Six-Functor Formalisms`)
- **Contribution:** [#9837 — `contributions/2026-12-05_syntomic_six_functors/NOTE.md`](../contributions/2026-12-05_syntomic_six_functors/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10329` | **Lemma ID:** `LEM-2026-12-05-333316106`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_syntomic_six_functors.py`, `-W error`, 64 exact Breuil-Kisin/6FF-dualizing/profinite-stack checks, sha256 `147d33b6541e0cf7c73a1ea5fe5c43834d69bc507bb72eb71f3e40ce00595ade`) + Lean 4.36.0 (`SyntomicSixFunctors.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `147d33b6541e0cf7c73a1ea5fe5c43834d69bc507bb72eb71f3e40ce00595ade`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Solid syntomification 6FF (`Theorem A`): embeds formal stacks into Clausen-Scholze analytic stacks where !-able maps admit f_!, f^! and dualizable objects equal Perf(X^{syn}).
- Poincare duality & etale locus (`Corollary`, `Theorem B`): obtains trace maps and generic-fiber 6FF whose dualizable objects match bounded lisse etale Z_p-sheaves.
- Abstract smoothness criterion (`Theorem C`): derives f^!(1_S) ~= 1_X(d) from additive orientations and elementary blow-up excision.
