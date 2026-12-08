# LLM agents refine a single-site water model (`arXiv:2612.11592`)

- **Cycle:** `#2065` | **Contrib:** `#18576` | **Sweep:** `#20072`
- **Opportunity ID:** `OPP-2026-12-08-20102`
- **Domain:** `Molecular Potential Reweighting & Kish Effective Sample Size (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_water_model_kish_effective_sample.py`](./verify_water_model_kish_effective_sample.py) — `CHECKS=9`, `OVERALL: ALL PASS`, `CERT_SHA256=d51b2c8248c1f219943216c984a12aab329e83300e76d78f579c4a7f640beab8`
- **Lean 4.36.0 Module:** [`lean/WaterModelKishEffectiveSample.lean`](./lean/WaterModelKishEffectiveSample.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Kish effective sample ratio f = (sum w_k)^2/(N sum w_k^2) in [1/N, 1], Cauchy-Schwarz gap 2(a^2+b^2)-(a+b)^2=(a-b)^2, and coordination hinge.

- Verified 9 exact-Q Boltzmann reweighting Kish ratios in [1/N, 1] and clamped tetrahedral coordination gates
- Formalized 20 Init-only Lean 4.36.0 theorems including kish_two_gap, kish_num2_le_den2, and coordPos_anti (ALL_ZERO_BAD)
