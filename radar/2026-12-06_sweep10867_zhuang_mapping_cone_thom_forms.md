# Sweep #10867 — Mapping Cone Mathai-Quillen Berezin Thom Form U & Smooth Transgression Formula (`arXiv:2603.25087`, Cycle #870)

- **Date:** 2026-12-06
- **Paper:** *Mapping cone Thom forms*, `arXiv:2603.25087` (`Mathai-Quillen Thom Forms, Mapping Cone Differential Forms & Berezin Integration`)
- **Contribution:** [#10318 — `contributions/2026-12-06_zhuang_mapping_cone_thom_forms/NOTE.md`](../contributions/2026-12-06_zhuang_mapping_cone_thom_forms/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10897` | **Lemma ID:** `LEM-2026-12-06-333316229`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_zhuang_mapping_cone_thom_forms.py`, `-W error`, 35 exact mapping-cone d^omega-closure/antisymmetric curvature/Berezin Pfaffian checks, sha256 `120f3ebcd49fadc6bf9a946697205e7c570d7401c7feefc0663839e851616a9d`) + Lean 4.36.0 (`ZhuangMappingConeThomForms.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `120f3ebcd49fadc6bf9a946697205e7c570d7401c7feefc0663839e851616a9d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Mapping cone Mathai-Quillen Thom form (Theorem main result): constructs closed pair U in Omega^n(E) (+) Omega^{n-1}(E) satisfying d^omega(U) = 0 and int_{E/M} U = (1, 0).
- Skew-adjoint mapping cone Bianchi & transgression (Theorem main result 2): proves d/dt U_t = d^omega(psi_t, rho_t) under smooth deformations (nabla_t, Phi_t).
- Generalized twisted differential geometry: bridges twisted differential K-theory / Mathai-Quillen localization with relative cone cohomology.
