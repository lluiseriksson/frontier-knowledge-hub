# Sweep #30930 — A Haar-like uniqueness property for measures on the places of Q-bar (`arXiv:2612.17159`, Cycle #3579)

- **Date:** 2026-12-11
- **Paper:** *A Haar-like uniqueness property for measures on the places of Q-bar*, `arXiv:2612.17159` (`Number Theory (math.NT)`)
- **Contribution:** [#27694 — `contributions/2026-12-11_haar_like_measure_places_qbar/NOTE.md`](../contributions/2026-12-11_haar_like_measure_places_qbar/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30390` | **Verifier SHA-256:** `96fce717800dcfe019f9ad8a4fe8f84acf9ce04e51798637409085069de45742`
- **Verification:** **CLEAN PASS** — `python -W error verify_haar_like_measure_places_qbar.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HaarLikeMeasurePlacesQbar.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q number-theory suites confirming local-global degree normalization sum lambda = 1 above each prime p and Radon-Nikodym tower invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including radon_nikodym_splitting_invariance, local_global_degree_partition_two, and positive_witness_local_degree_ge_one (ALL_ZERO_BAD)
