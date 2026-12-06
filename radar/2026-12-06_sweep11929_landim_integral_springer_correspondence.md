# Sweep #11929 — Integral Derived Springer Correspondence via Reduced Motives on Quotient Stacks (`arXiv:2509.18280`, Cycle #1042)

- **Date:** 2026-12-06
- **Paper:** *An Integral Springer Correspondence*, `arXiv:2509.18280` (`Geometric Representation Theory, Motivic Homotopy Theory & Algebraic Stacks`)
- **Contribution:** [#11198 — `contributions/2026-12-06_landim_integral_springer_correspondence/NOTE.md`](../contributions/2026-12-06_landim_integral_springer_correspondence/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11959` | **Lemma ID:** `LEM-2026-12-06-333316401`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_landim_integral_springer_correspondence.py`, `-W error`, 1080 checks: flag variety [n]!_{q^2} Poincare polynomial & Lusztig-Spaltenstein Levi centralizer divisibility across SL_n) + Lean 4.36.0 (`LandimIntegralSpringerCorrespondence.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `a8915b58c00120ddca4ccabb473e32ea606587d33db242a8133fd05c192f6cc9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Integral Tilting Weight Structure (Thm. thm:springer_setup): extends reduced motives to quotient stacks with finitely many orbits under (PT), (FO), (RG) via pointwise pure Tate tilting objects.
- Derived Springer & Levi Permanence (Thm. thm:springer_correspondence): lifts rational motivic Springer theory to rather-good Z[1/p]-algebras using Lusztig-Spaltenstein component group divisibility.
