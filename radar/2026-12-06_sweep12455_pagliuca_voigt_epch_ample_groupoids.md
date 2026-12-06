# Sweep #12455 — Pagliuca-Voigt (arXiv:2506.06503): Equivariant Periodic Cyclic Homology for Ample Groupoids (`arXiv:2506.06503`, Cycle #1123)

- **Date:** 2026-12-06
- **Paper:** *Equivariant periodic cyclic homology for ample groupoids*, `arXiv:2506.06503` (`math.KT`)
- **Contribution:** [#11660 — `contributions/2026-12-06_pagliuca_voigt_epch_ample_groupoids/NOTE.md`](../contributions/2026-12-06_pagliuca_voigt_epch_ample_groupoids/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12485` | **Lemma ID:** `LEM-2026-12-06-333316482`
- **Verification:** **CLEAN PASS** — 7 zero-float groupoid convolution, paracomplex & Green-Julg checks pass (SHA-256 `261829b38fb26b9f3231c0e4786195d936752a8dc24fa1ba178631f0616acdf6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified convolution associativity & local units for Pair(4) and action groupoid S_3 |x X, plus exact Green-Julg HH_0 decomposition summing stabilizer conjugacy classes across orbits.
Checked paracomplex equivariant X-complex curvature T_g^{n+1} = g and exact curvature vanishing on the invariant locus.
Formalized 20 constructive Lean 4.36.0 theorems proving PairMor categorical composition, 3-fold twisted cyclic curvature, Green-Julg orbit sum, and 2-periodicity.
