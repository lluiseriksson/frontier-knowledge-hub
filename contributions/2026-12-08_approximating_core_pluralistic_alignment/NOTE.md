# Approximating the Core: Algorithms, Hardness, and Applications to Pluralistic Alignment (`arXiv:2612.10875`)

- **Cycle:** `#1968` | **Contrib:** `#18479` | **Sweep:** `#19975`
- **Opportunity ID:** `OPP-2026-12-08-20005`
- **Domain:** `Computer Science & Game Theory (cs.GT)`
- **Python Verifier (`-W error`):** [`verify_approximating_core_pluralistic_alignment.py`](./verify_approximating_core_pluralistic_alignment.py) — `CHECKS=241`, `OVERALL: ALL PASS`, `CERT_SHA256=efd92f544d40b32dcbfdffd213a3df83a4f62cf6032021394055e60b4a6130d8`
- **Lean 4.36.0 Module:** [`lean/ApproximatingCorePluralisticAlignment.lean`](./lean/ApproximatingCorePluralisticAlignment.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Guarantees (e/(e-1))-core fairness via incremental Nash bargaining on divisible public goods and applies Foley core bounds to pluralistic LLM alignment.

- Verified 241 exact-Q proportional-fairness 1-core KKT coalition obstacles and Taylor-bracketed alpha in (1.5819, 1.5820) incremental Nash schedules
- Formalized 20 Init-only Lean 4.36.0 theorems including coreBlockingGap_scale, etaDenom_one_complement, and welfareProduct2_monotone (ALL_ZERO_BAD)
