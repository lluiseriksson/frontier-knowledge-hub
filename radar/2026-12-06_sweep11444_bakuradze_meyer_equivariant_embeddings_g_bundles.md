# Sweep #11444 — On Equivariant Embeddings and Unstabilisation of G-Vector Bundles via Stabiliser Multiplicities (`arXiv:2511.00734`, Cycle #1002)

- **Date:** 2026-12-06
- **Paper:** *On equivariant embeddings of G-bundles*, `arXiv:2511.00734` (`Equivariant K-Theory, Real/Quaternionic Vector Bundles & Topological Phases`)
- **Contribution:** [#10782 — `contributions/2026-12-06_bakuradze_meyer_equivariant_embeddings_g_bundles/NOTE.md`](../contributions/2026-12-06_bakuradze_meyer_equivariant_embeddings_g_bundles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11474` | **Lemma ID:** `LEM-2026-12-06-333316361`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_bakuradze_meyer_equivariant_embeddings_g_bundles.py`, `-W error`, 34 checks) + Lean 4.36.0 (`BakuradzeMeyerEquivariantEmbeddingsGBundles.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `eb6666b3351fcdf8fc1302c29acebfe219efe2a9f6b2b734e8e1f0871d3acca2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Equivariant Unstabilisation via Multiplicities (Sections 3-5): upgrades classical rank stabilization to stabiliser-irrep multiplicity thresholds for compact G.
- Symmetry-Protected Topological Phases (Sections 2 & 7): realizes real/quaternionic time-reversal bundles via Z/4, D_4, Q_8 and proves stability matches isomorphism under point reflection for dim <= 4.
