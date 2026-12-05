# Sweep #10367 — Split Cofiber Sequence MML = MSL + Sigma^{2,1}MGL & Full Slice Computation (`arXiv:2606.12001`, Cycle #815)

- **Date:** 2026-12-05
- **Paper:** *On the metalinear algebraic cobordism spectrum*, `arXiv:2606.12001` (`Motivic Cobordism Spectra, Slices & Real Etale Decomposition`)
- **Contribution:** [#9905 — `contributions/2026-12-05_nandy_zolotarev_mml_cobordism/NOTE.md`](../contributions/2026-12-05_nandy_zolotarev_mml_cobordism/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10397` | **Lemma ID:** `LEM-2026-12-05-333316174`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_nandy_zolotarev_mml_cobordism.py`, `-W error`, 94 exact partition/slice/Stong-pullback checks, sha256 `a5d0a6edbc1c79a1a95d57a41801475be8c72025b3bf16cbefc06fd0afc498a0`) + Lean 4.36.0 (`NandyZolotarevMmlCobordism.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `a5d0a6edbc1c79a1a95d57a41801475be8c72025b3bf16cbefc06fd0afc498a0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Split MSL-module decomposition (Theorem A): resolves Morel's question by showing MSL -> MML is not an equivalence but splits as MML ~= MSL (+) Sigma^{2,1}MGL.
- Milnor-Witt stems & Stong pullback (Propositions B, D): computes pi_{n,n}(MML) = K^{MW}_{-*}(F) and identifies the geometric diagonal with Stong's complex-spin cobordism.
- Explicit slices & 1/2-module splitting (Theorems C, E): computes all slices s_q(MML) and splits Mod_MML(SH(F))[1/2] into MGL-modules and real-etale MSO-modules.
