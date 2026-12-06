# Sweep #11399 — Homological Stability and Cofinality Criteria for Symmetric Bilinear Form Automorphisms (`arXiv:2512.13469`, Cycle #957)

- **Date:** 2026-12-06
- **Paper:** *Homological stability for automorphisms of symmetric bilinear forms*, `arXiv:2512.13469` (`Homological Stability, Hermitian K-Theory & Arithmetic Groups`)
- **Contribution:** [#10737 — `contributions/2026-12-06_nadig_homological_stability_bilinear_forms/NOTE.md`](../contributions/2026-12-06_nadig_homological_stability_bilinear_forms/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11429` | **Lemma ID:** `LEM-2026-12-06-333316316`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_nadig_homological_stability_bilinear_forms.py`, `-W error`, 552 exact mod-2 square/parity checks over Z, Z[i], Z[omega], D=-7 counterexample & Lagrangian checks, sha256 `ade810f71e846a05831f442b2b9de88515655a7b86aea31c793a47d3485c0ab5`) + Lean 4.36.0 (`NadigHomologicalStabilityBilinearForms.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `ade810f71e846a05831f442b2b9de88515655a7b86aea31c793a47d3485c0ab5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Cofinality & Parity Classification (Theorem 1.2): characterizes cofinal symmetric bilinear forms via finite dimension of R/(2) over squares U(R) and maximal parity P(M) = R/(2).
- Metabolic Homological Stability & O(diag(1,-1)^n) Cohomology (Theorem 1.3 & Corollary 1.5): establishes slope-1/4 stability without inverting 2 and determines stable F_2/F_p cohomology up to (n-9)/2.
