# Sweep #11904 — Higher Regulators of Picard Modular Surfaces and GU(2,1) Motivic Classes (`arXiv:2510.08708`, Cycle #1017)

- **Date:** 2026-12-06
- **Paper:** *On higher regulators of Picard modular surfaces*, `arXiv:2510.08708` (`Arithmetic Geometry, Shimura Varieties & Motivic Cohomology`)
- **Contribution:** [#11173 — `contributions/2026-12-06_shi_picard_modular_higher_regulators/NOTE.md`](../contributions/2026-12-06_shi_picard_modular_higher_regulators/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11934` | **Lemma ID:** `LEM-2026-12-06-333316376`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_shi_picard_modular_higher_regulators.py`, `-W error`, 139 checks: exact Z[i] GU(2,1) Hermitian subgroup embedding & Gysin/branching rank checks) + Lean 4.36.0 (`ShiPicardModularHigherRegulators.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `de66751b23ecf7fb0695969a5add147135604f148fd3dab9805124f3c106d154`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Motivic Boundary Vanishing on Picard Modular Surfaces: lifts Eis^n_M(phi_f) into the interior motive Gr_0 M_{gm}(V(2)) and Ext^1_{MHS}(1, H^2_{B,!}(S,V(2))).
- Non-Triviality & Beilinson Regulator Comparison: links rational motivic and de Rham-Betti periods to non-critical values L(M_{et}(pi_f, V(2)), 0).
