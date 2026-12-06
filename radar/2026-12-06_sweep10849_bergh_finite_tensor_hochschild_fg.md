# Sweep #10849 — Equivalence of Finite-Generation Fgt(C) for Finite Tensor Categories & Fg(End(P)^op) via Deligne C boxtimes C^vee (`arXiv:2604.20491`, Cycle #852)

- **Date:** 2026-12-06
- **Paper:** *On the cohomology of finite tensor categories*, `arXiv:2604.20491` (`Finite Tensor Categories, Etingof-Ostrik Conjecture & Hochschild Cohomology`)
- **Contribution:** [#10300 — `contributions/2026-12-06_bergh_finite_tensor_hochschild_fg/NOTE.md`](../contributions/2026-12-06_bergh_finite_tensor_hochschild_fg/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10879` | **Lemma ID:** `LEM-2026-12-06-333316211`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_bergh_finite_tensor_hochschild_fg.py`, `-W error`, 142 exact Hilbert-Serre/Eckmann-Shapiro/Deligne checks, sha256 `a55c561d32fc396dbbd893dd208fa81854407a68abf0b2fdd3f688cc6f76ed7c`) + Lean 4.36.0 (`BerghFiniteTensorHochschildFg.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `a55c561d32fc396dbbd893dd208fa81854407a68abf0b2fdd3f688cc6f76ed7c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Generalized Eckmann-Shapiro lemma (Lemma lem:ES): establishes right H^*(C)-module isomorphism Ext_C^*(X,Y) ~= Ext_C^*(1, Y otimes X^*).
- Fgt-to-Fg bridge (Theorem thm:main): Fg(End_C(P)^op) => Fgt(C) over any field k, equivalence across all projective generators and Morita models.
- Algebraically closed converse & Krull equality: Deligne tensor C boxtimes C^vee proves Fgt(C) => Fg(End_C(P)^op) and gamma(H^*(C)) = gamma(HH^*(A)).
