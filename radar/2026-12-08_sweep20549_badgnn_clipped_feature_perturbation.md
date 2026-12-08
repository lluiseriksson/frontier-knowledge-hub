# Sweep #20549 — BadGNN: Multi-Class, Adaptive, and Learnable Graph Backdoor Attack (`arXiv:2612.11681`, Cycle #2097)

- **Date:** 2026-12-08
- **Paper:** *BadGNN: Multi-Class, Adaptive, and Learnable Graph Backdoor Attack*, `arXiv:2612.11681` (`Graph Backdoor Security & Bilevel Optimization (cs.LG, cs.CR)`)
- **Contribution:** [#18763 — `contributions/2026-12-08_badgnn_clipped_feature_perturbation/NOTE.md`](../contributions/2026-12-08_badgnn_clipped_feature_perturbation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20579` | **Verifier SHA-256:** `5e4d158f575cb2adb2be933adf5ed04a4ba6a6f7c453c038a7728254497836bc`
- **Verification:** **CLEAN PASS** — `python -W error verify_badgnn_clipped_feature_perturbation.py` -> `CHECKS=26`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BadgnnClippedFeaturePerturbation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 26 exact-Q clipped trigger perturbations and clean-poison convex interpolations across alpha in [0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including clipFeats_idem, trigFeat_zero_sig, and bilevelMix_upper (ALL_ZERO_BAD)
