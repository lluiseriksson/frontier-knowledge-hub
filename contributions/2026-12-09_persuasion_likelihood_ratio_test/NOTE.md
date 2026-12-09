# Paradigm Persuasion: Strategic Bundling of Evidence (`arXiv:2612.10748`)

- **Cycle:** `#2445` | **Contrib:** `#20571` | **Sweep:** `#22677`
- **Opportunity ID:** `OPP-2026-12-09-22267`
- **Domain:** `Bayesian Persuasion & Neyman-Pearson Bundling (econ.TH)`
- **Python Verifier (`-W error`):** [`verify_persuasion_likelihood_ratio_test.py`](./verify_persuasion_likelihood_ratio_test.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5538e01ccfcdeb36c4664ff717de6b20ca1f031cbcfb28024639457da01c5352`
- **Lean 4.36.0 Module:** [`lean/PersuasionLikelihoodRatioTest.lean`](./lean/PersuasionLikelihoodRatioTest.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ancillary likelihood-ratio normalization E_0[L] = 1, unbiasedness E_1[phi] >= E_0[phi], and randomized threshold test [0, 1] monotonicity.

- Verified 3 exact-Q ancillary likelihood normalization, Neyman-Pearson budget exhaustion, and pooling-vs-bundling checks
- Formalized 20 Init-only Lean 4.36.0 theorems including np_power_ge_size, thresh_test_monotone_x, and thresh_test_le_scale (ALL_ZERO_BAD)
