# Sweep #19986 — Activation Space Learning for Out-of-Distribution Detection (`arXiv:2612.11303`, Cycle #1979)

- **Date:** 2026-12-08
- **Paper:** *Activation Space Learning for Out-of-Distribution Detection*, `arXiv:2612.11303` (`Machine Learning & Out-of-Distribution Detection (cs.LG)`)
- **Contribution:** [#18490 — `contributions/2026-12-08_activation_space_ood_detection/NOTE.md`](../contributions/2026-12-08_activation_space_ood_detection/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20016` | **Verifier SHA-256:** `146d9a44c12c573e95aea711c56e0d45262f4dd81af4112a205ab3c2991f3cf0`
- **Verification:** **CLEAN PASS** — `python -W error verify_activation_space_ood_detection.py` -> `CHECKS=17`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ActivationSpaceOodDetection.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 17 exact-Q epsilon-regularized weight normalizations, convex partition-mean envelopes, and logistic score complement symmetries
- Formalized 20 Init-only Lean 4.36.0 theorems including normDenomPos_strict, partSum2_lower_envelope, and oodMargin_scale (ALL_ZERO_BAD)
