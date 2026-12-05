# Sweep #10333 — Representation Homology Vanishing & Formal Smoothness Characterization via Arbitrary Coefficients (`arXiv:2607.19654`, Cycle #781)

- **Date:** 2026-12-05
- **Paper:** *Derived representation schemes with arbitrary coefficients and associative smoothness*, `arXiv:2607.19654` (`Noncommutative Algebraic Geometry, Derived Representation Schemes & Associative Smoothness`)
- **Contribution:** [#9871 — `contributions/2026-12-05_guanyu_li_drep_smoothness/NOTE.md`](../contributions/2026-12-05_guanyu_li_drep_smoothness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10363` | **Lemma ID:** `LEM-2026-12-05-333316140`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_guanyu_li_drep_smoothness.py`, `-W error`, 707 exact (n_3)_+/quantum-Jordan/free-Sym-rep checks, sha256 `e04390b5a342d6b346877184eb88a99f90c339b63e95b25f3ced36e82fa3be09`) + Lean 4.36.0 (`GuanyuLiDrepSmoothness.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e04390b5a342d6b346877184eb88a99f90c339b63e95b25f3ced36e82fa3be09`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Cotangent-Neeman smoothness vanishing (`Thm_SmoothnessHigherVanishing`): eliminates local-finiteness assumptions of semifree DG resolutions.
- Complete finite-dimensional criterion (`Prop_FinDimAlg`): characterizes formal smoothness iff higher HR vanishes over all finite-dimensional test algebras M.
- Strict non-matrix gain: exhibits HR_1 != 0 for quantum and Jordan planes tested against the 3-dim nilpotent algebra (n_3)_+.
