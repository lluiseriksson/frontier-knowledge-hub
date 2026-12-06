# Sweep #11923 — Wild Representation Type via Complexity Three in Finite Tensor Categories (`arXiv:2509.20853`, Cycle #1036)

- **Date:** 2026-12-06
- **Paper:** *On the representation type of a finite tensor category*, `arXiv:2509.20853` (`Finite Tensor Categories, Hopf Algebras & Representation Theory`)
- **Contribution:** [#11192 — `contributions/2026-12-06_bergh_plavnik_tensor_wild_rep/NOTE.md`](../contributions/2026-12-06_bergh_plavnik_tensor_wild_rep/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11953` | **Lemma ID:** `LEM-2026-12-06-333316395`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_bergh_plavnik_tensor_wild_rep.py`, `-W error`, 46 checks: exact Koszul Betti growth binom(n+2,2) & F_p Crawley-Boevey non-isomorphic module family checks) + Lean 4.36.0 (`BerghPlavnikTensorWildRep.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `9a6793049b9f496137163a34c5b1523db69fafde197277c4406d715ba617daa7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Complexity-Three Wildness Criterion (Thm. 3.1): transports Farnsteiner's cohomological wildness theorem from Hopf algebras to finite exact module categories over finite tensor categories.
- Support Varieties & One-Parameter Families: uses generalized Carlson L_zeta-modules and Auslander-Reiten translations tau ~= Omega^2_Gamma(_nu(-)) to satisfy Crawley-Boevey's wildness condition.
