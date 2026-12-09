# Whose Threshold? Ambiguity Aversion, Medical Testing, and Preventive Care under Health Insurance (`arXiv:2612.10970`)

- **Cycle:** `#2340` | **Contrib:** `#20076` | **Sweep:** `#22127`
- **Opportunity ID:** `OPP-2026-12-09-22157`
- **Domain:** `Health Economics & Ambiguity Aversion Thresholds (econ.GN)`
- **Python Verifier (`-W error`):** [`verify_ambiguity_threshold_ratio.py`](./verify_ambiguity_threshold_ratio.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d421fc01ef164ed2368463da6a56457dfcf45c5a062a1216ea2cf63dfbd00e6f`
- **Lean 4.36.0 Module:** [`lean/AmbiguityThresholdRatio.lean`](./lean/AmbiguityThresholdRatio.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies smooth ambiguity treatment threshold ratio mu_bar = (phi(u(c)) - V^-)/(V^+ - V^-) in (0, 1] and affine invariance.

- Verified 3 exact-Q ambiguity threshold ratios confirming (0, 1] enclosure and scale-shift invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including threshNum_plus_gap, thresh_shift_invariance_num, and thresh_cross_mono (ALL_ZERO_BAD)
