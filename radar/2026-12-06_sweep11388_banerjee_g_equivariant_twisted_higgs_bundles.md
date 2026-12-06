# Sweep #11388 — Haar Splitting & Classification of G-Equivariant Twisted Higgs & Non-Split PGL(2) Co-Higgs Bundles on CP^1 (`arXiv:2611.36513`, Cycle #946)

- **Date:** 2026-12-06
- **Paper:** *G-equivariant structures of twisted Higgs bundles*, `arXiv:2611.36513` (`Higgs Bundles, Equivariant Vector Bundles & Algebraic Geometry`)
- **Contribution:** [#10726 — `contributions/2026-12-06_banerjee_g_equivariant_twisted_higgs_bundles/NOTE.md`](../contributions/2026-12-06_banerjee_g_equivariant_twisted_higgs_bundles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11418` | **Lemma ID:** `LEM-2026-12-06-333316305`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_banerjee_g_equivariant_twisted_higgs_bundles.py`, `-W error`, 133 exact (-I_2) parity selection, diagonal C_{2m} Molien invariant dimensions on H^0(O(k)), and Z/2 Haar projector idempotence checks, sha256 `5870a1d7a3cce85612916a6f6503be5232fe8d358da6a885ad0a1f639cd12a7b`) + Lean 4.36.0 (`BanerjeeGEquivariantTwistedHiggsBundles.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `5870a1d7a3cce85612916a6f6503be5232fe8d358da6a885ad0a1f639cd12a7b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Haar-Averaged Equivariant Classification (Theorems maintheorem1, maintheorem2): transfers Birkhoff-Grothendieck Harder-Narasimhan splits equivariantly via compact subgroup Haar integration.
- Non-Split Co-Higgs Parity Structure (Theorems maintheorem3, maintheorem4): classifies H < PGL(2,C) co-Higgs blocks by (-I_2)-eigenvalues (-1)^{a_i} on line summands and modules.
