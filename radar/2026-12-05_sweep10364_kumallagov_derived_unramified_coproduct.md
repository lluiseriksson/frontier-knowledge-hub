# Sweep #10364 — Direct-Sum Preservation for R^1_{nr,R} and Categorical Griffiths Obstruction for R^2_{nr,R} (`arXiv:2606.15451`, Cycle #812)

- **Date:** 2026-12-05
- **Paper:** *A coproduct obstruction for derived unramified cohomology*, `arXiv:2606.15451` (`Motivic Sheaves, Derived Unramified Cohomology & Griffiths Groups`)
- **Contribution:** [#9902 — `contributions/2026-12-05_kumallagov_derived_unramified_coproduct/NOTE.md`](../contributions/2026-12-05_kumallagov_derived_unramified_coproduct/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10394` | **Lemma ID:** `LEM-2026-12-05-333316171`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_kumallagov_derived_unramified_coproduct.py`, `-W error`, 155 exact Z[1/p]-unit/direct-sum/Griffiths checks, sha256 `46816a2ac12f20a455623662f23dc1fd1f4d2936f2ab4e944339432e97142a6d`) + Lean 4.36.0 (`KumallagovDerivedUnramified.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `46816a2ac12f20a455623662f23dc1fd1f4d2936f2ab4e944339432e97142a6d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Kahn-Sujatha question resolved at p^{-1}: proves R^1_{nr,R} preserves arbitrary small coproducts after inverting p (and unconditionally for smooth projective varieties).
- Categorical R^2_{nr,R} obstruction: isolates the failure of direct-sum commutation in degree 2 as subsuming the classical Griffiths group.
- Torsion & surface applications: establishes torsion-order bounds and a correspondence-detection theorem on algebraic surfaces.
