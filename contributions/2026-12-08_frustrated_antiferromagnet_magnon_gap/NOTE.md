# Field-Induced Neel Vector Rotation and Magnon Gap in the Frustrated Antiferromagnet GdIn3 (`arXiv:2612.11246`)

- **Cycle:** `#1976` | **Contrib:** `#18487` | **Sweep:** `#19983`
- **Opportunity ID:** `OPP-2026-12-08-20013`
- **Domain:** `Strongly Correlated Electrons & Frustrated Magnetism (cond-mat.str-el)`
- **Python Verifier (`-W error`):** [`verify_frustrated_antiferromagnet_magnon_gap.py`](./verify_frustrated_antiferromagnet_magnon_gap.py) — `CHECKS=49`, `OVERALL: ALL PASS`, `CERT_SHA256=dc1748f93003840fa0c4a1cb9ed88b5f0f4c1cc72bf8371d5d172588435b27fb`
- **Lean 4.36.0 Module:** [`lean/FrustratedAntiferromagnetMagnonGap.lean`](./lean/FrustratedAntiferromagnetMagnonGap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Determines J1-J2-J3 mean-field Neel ordering T_N = 2S(S+1)/(3k_B)(2J1+4J2-8J3), easy-axis Zeeman reversal invariants, and spin-flop critical fields.

- Verified 49 exact-Q Gd^{3+} spin-7/2 Casimir factors (2S(S+1)/3 = 21/2), frustration instability thresholds, and Zeeman parity splits
- Formalized 20 Init-only Lean 4.36.0 theorems including neelExchangeSum_zero_frustrated, anisoZeeman_time_reversal_sum, and anisoZeeman_field_ordering (ALL_ZERO_BAD)
