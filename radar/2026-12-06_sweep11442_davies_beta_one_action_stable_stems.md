# Sweep #11442 — Chromatic Height-2 Beta_1-Action and 144-Periodic Families in the 3-Primary Stable Stems (`arXiv:2511.02324`, Cycle #1000)

- **Date:** 2026-12-06
- **Paper:** *Revisiting the beta_1-action on the 3-primary stable homotopy groups of spheres*, `arXiv:2511.02324` (`Chromatic Homotopy Theory, Stable Homotopy Groups of Spheres & TMF`)
- **Contribution:** [#10780 — `contributions/2026-12-06_davies_beta_one_action_stable_stems/NOTE.md`](../contributions/2026-12-06_davies_beta_one_action_stable_stems/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11472` | **Lemma ID:** `LEM-2026-12-06-333316359`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_davies_beta_one_action_stable_stems.py`, `-W error`, 112 checks) + Lean 4.36.0 (`DaviesBetaOneActionStableStems.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `9a0d9769071f061087fec0fd8bde1ed4bb7019a8a73ed867a002c26ca84e7008`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Sharp 144-Periodic Divided Beta-Family Classification (Theorem A & Corollary B): unifies and generalizes Toda and Shimomura's vanishing/nonvanishing thresholds across 144-periodic chromatic height-2 families.
- J^2 Hurewicz Image & Synthetic Detection (Theorem C): proves nonvanishing of mixed Toda-bracket families vanishing in TMF and determines the exact divided beta mod-tau Hurewicz image.
