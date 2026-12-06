# Sweep #10905 — Direct Monoidal Invariance of Finite Hopf Global Dimension Without Bijective Antipode (`arXiv:2602.12731`, Cycle #908)

- **Date:** 2026-12-06
- **Paper:** *Monoidal invariance of the cohomological dimension of Hopf algebras: the finite case*, `arXiv:2602.12731` (`Hopf Algebras, Monoidal Comodule Categories & Cohomological Dimension`)
- **Contribution:** [#10356 — `contributions/2026-12-06_bichon_monoidal_hopf_cohom_dim/NOTE.md`](../contributions/2026-12-06_bichon_monoidal_hopf_cohom_dim/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10935` | **Lemma ID:** `LEM-2026-12-06-333316267`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_bichon_monoidal_hopf_cohom_dim.py`, `-W error`, 2905 exact hereditary quiver path-algebra gldim and Hopf 2-cocycle twist checks, sha256 `197955874e6c6e82de17c9f0807055c5aa4884671d5397ea245ffc2ce5a40474`) + Lean 4.36.0 (`BichonMonoidalHopfCohomDim.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `197955874e6c6e82de17c9f0807055c5aa4884671d5397ea245ffc2ce5a40474`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Monoidal global-dimension invariance without antipode bijectivity (Theorem thm:cd0): gives a direct Ext-adjunction proof avoiding Ren-Zhu's Gorenstein machinery.
- Projective-dimension preservation for Hopf-Galois functors (Propositions prop:pd, prop:adjcan): proves pd(X) = pd(F(X)) via exact adjoints satisfying add(G(Proj)) = Proj.
