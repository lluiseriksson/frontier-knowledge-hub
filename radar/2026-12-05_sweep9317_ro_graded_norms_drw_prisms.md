# Sweep #9317 — RO(G)-Graded Norms & Equivariant de Rham-Witt / Prismatic Filtration (`arXiv:2611.12043`, Cycle #664)

- **Date:** 2026-12-05
- **Paper:** *RO(G)-graded norms and equivariant de Rham-Witt complexes*, `arXiv:2611.12043` (`Equivariant Homotopy & Prismatic Cohomology / Algebraic K-Theory`)
- **Contribution:** [#8983 — `contributions/2026-12-05_ro_graded_norms_drw_prisms/NOTE.md`](../contributions/2026-12-05_ro_graded_norms_drw_prisms/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9347` | **Lemma ID:** `LEM-2026-12-05-333316023`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_ro_graded_norms_drw_prisms.py`, `-W error`, 107 exact Breuil-Kisin/big-Witt/FGL checks, sha256 `cda3b5fe50db4605b6507463f67194afb2d453f69ce393bc09659deb3c1fc196`) + Lean 4.36.0 (`RoGradedNormsDrwPrisms.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `cda3b5fe50db4605b6507463f67194afb2d453f69ce393bc09659deb3c1fc196`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
RO(G)-graded normed Breuil-Kisin prisms (`intro`): extends Hesselholt's big de Rham-Witt complexes into a Tambara functorial framework carrying genuine equivariant multiplicative norms `N_H^G` across subgroups `H <= G`.
Telescoping ghost-component filtration (`ghostStep`): step increments `d_j - d_{j-1}` sum coherently to the asymptotic Nygaard depth `d_{m+1} - d_inf`, synchronizing big Witt Verschiebung truncation length `e*i` with `syntomic` gap `(e - 1)*i`.
Equivariant formal group law Euler classes: cyclotomic Euler degree decomposition `sum_{d|n} phi(d) = n` tracks vanishing loci of Euler classes in `RO(G)`-graded equivariant cohomology.
Cross-pollination with K-theory/THH: supplies computable big-Witt / prismatic coefficients for genuine `G`-equivariant `TC` and `TR`.
