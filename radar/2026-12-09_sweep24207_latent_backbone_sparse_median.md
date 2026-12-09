# Sweep #24207 — Scalable joint learning of shared and state-specific directed networks from multi-state count data (`arXiv:2612.10244`, Cycle #2641)

- **Date:** 2026-12-09
- **Paper:** *Scalable joint learning of shared and state-specific directed networks from multi-state count data*, `arXiv:2612.10244` (`Machine Learning & Graphical Models (stat.ML, cs.LG)`)
- **Contribution:** [#21876 — `contributions/2026-12-09_latent_backbone_sparse_median/NOTE.md`](../contributions/2026-12-09_latent_backbone_sparse_median/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24112` | **Verifier SHA-256:** `1bbda1cd61ff01e659ad87553b23046c0501dc7f3ac5286432758898edc650b7`
- **Verification:** **CLEAN PASS** — `python -W error verify_latent_backbone_sparse_median.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LatentBackboneSparseMedian.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q sparse backbone shrinkage threshold, weighted L1 KKT breakpoint optimality (c* = 1/4), and state delta reconstruction checks
- Formalized 20 Init-only Lean 4.36.0 theorems including shrinkage_margin_two_states, shrinkage_zero_optimal, and shrinkage_strict_unique (ALL_ZERO_BAD)
