# A Haar-like uniqueness property for measures on the places of Q-bar (`arXiv:2612.17159`)

- **Cycle:** `#3579` | **Contrib:** `#27694` | **Sweep:** `#30930`
- **Opportunity ID:** `OPP-2026-12-11-30390`
- **Domain:** `Number Theory (math.NT)`
- **Python Verifier (`-W error`):** [`verify_haar_like_measure_places_qbar.py`](./verify_haar_like_measure_places_qbar.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=96fce717800dcfe019f9ad8a4fe8f84acf9ce04e51798637409085069de45742`
- **Lean 4.36.0 Module:** [`HaarLikeMeasurePlacesQbar.lean`](./HaarLikeMeasurePlacesQbar.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Allcock-Vaaler Galois-invariant measure uniqueness on places of Q-bar (eq:LambdaMeasure, eq:MainCorrespondenceEq): fiber normalization sum_{v | p} [K_v : Q_p]/[K : Q] = 1, splitting-index cancellation in mu(Y(F,p))/lambda(Y(F,p)), and witness positivity.

- Verified 3 exact-Q number-theory suites confirming local-global degree normalization sum lambda = 1 above each prime p and Radon-Nikodym tower invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including radon_nikodym_splitting_invariance, local_global_degree_partition_two, and positive_witness_local_degree_ge_one (ALL_ZERO_BAD)
