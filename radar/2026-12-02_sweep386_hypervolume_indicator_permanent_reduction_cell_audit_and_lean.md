# Sweep #386 — Arithmetic Complexity of Hypervolume Indicator & Klee's Measure: Exact Cell-by-Cell Permanent <=_c HVC Certification (r=2,3) & Lean 4 Formalization (`arXiv:2612.01636`)

- **Date (UTC):** 2026-12-02T18:38:19Z
- **Original author(s):** Michael T. M. Emmerich ([arXiv:2612.01636](https://arxiv.org/abs/2612.01636))
- **Contribution:** `contributions/2026-12-02_hypervolume-indicator-permanent-reduction-cell-audit-and-lean` (#368)
- **Verification:** Python `0/0/0` (`9723691ff4b5d752`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **Exact Cell-by-Cell Geometric `Permanent <=_c HVC` Certification (`r = 2, 3`):** audits all `16` cells / `4` boxes for `r = 2` (recovering eq. 194 `Q_2(t) = 1 + 14t + 22t^2` identically) and all `512` cells / `18` boxes for `r = 3` (recovering exact `per_3 = 463`).
  - **Constructive Lean 4 Formalization (`5/5` theorems, `0 Classical.choice`, `2` axiom-free):** proves rook-attacking box count `r^2(r-1)`, forward-difference degree-2 coefficient extraction, and the Bringmann–Friedrich `#P` volume reduction identity.
