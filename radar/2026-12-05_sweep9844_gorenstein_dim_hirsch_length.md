# Sweep #9844 — Gorenstein Dimensions Equal Hirsch Length for Virtually Soluble Groups (`arXiv:2608.22386`, Cycle #737)

- **Date:** 2026-12-05
- **Paper:** *Gorenstein dimensions and Hirsch length of groups*, `arXiv:2608.22386` (`Homological Group Theory & Gorenstein Dimensions`)
- **Contribution:** [#9460 — `contributions/2026-12-05_gorenstein_dim_hirsch_length/NOTE.md`](../contributions/2026-12-05_gorenstein_dim_hirsch_length/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9874` | **Lemma ID:** `LEM-2026-12-05-333316096`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_gorenstein_dim_hirsch_length.py`, `-W error`, 130 exact Hirsch-additivity/Bredon/G.gldim-window checks, sha256 `6615283694b2dd4879f3c337a9c6332b057a9a10fb895ae737fa1a4b498d943c`) + Lean 4.36.0 (`GorensteinDimHirschLength.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `6615283694b2dd4879f3c337a9c6332b057a9a10fb895ae737fa1a4b498d943c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- FP_infty equality (`Theorem thm:Ghd=Gcd-FP` & `Corollary cor:GP-PGF-GF-dim`): proves Gpd_R M = Gfd_R M over any ring and Gcd_k G = Ghd_k G for FP_infty groups.
- Gorenstein Stallings-Swan (`Proposition prop:LHF`): non-locally-finite LH(F) groups satisfy Gcd_Z G = Ghd_Z G = 1 iff dim E_bar(G) = 1 (acting on trees with finite stabilizers).
- Torsion-tolerant Hirsch law (`Theorems thm:Ghd-Hir`, `thm:Gcd-Hir`): establishes Ghd_Z G = h(G) and sharp [h(G), h(G)+1] Gcd/global-dimension bounds.
