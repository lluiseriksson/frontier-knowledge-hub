# BadGNN: Multi-Class, Adaptive, and Learnable Graph Backdoor Attack (`arXiv:2612.11681`)

- **Cycle:** `#2097` | **Contrib:** `#18763` | **Sweep:** `#20549`
- **Opportunity ID:** `OPP-2026-12-08-20579`
- **Domain:** `Graph Backdoor Security & Bilevel Optimization (cs.LG, cs.CR)`
- **Python Verifier (`-W error`):** [`verify_badgnn_clipped_feature_perturbation.py`](./verify_badgnn_clipped_feature_perturbation.py) — `CHECKS=26`, `OVERALL: ALL PASS`, `CERT_SHA256=5e4d158f575cb2adb2be933adf5ed04a4ba6a6f7c453c038a7728254497836bc`
- **Lean 4.36.0 Module:** [`lean/BadgnnClippedFeaturePerturbation.lean`](./lean/BadgnnClippedFeaturePerturbation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies box-clipped trigger feature admissibility in [X_min, X_max], clip idempotence, and bilevel clean/poison convex objective bounds.

- Verified 26 exact-Q clipped trigger perturbations and clean-poison convex interpolations across alpha in [0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including clipFeats_idem, trigFeat_zero_sig, and bilevelMix_upper (ALL_ZERO_BAD)
