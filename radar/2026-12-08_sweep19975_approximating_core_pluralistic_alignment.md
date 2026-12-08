# Sweep #19975 — Approximating the Core: Algorithms, Hardness, and Applications to Pluralistic Alignment (`arXiv:2612.10875`, Cycle #1968)

- **Date:** 2026-12-08
- **Paper:** *Approximating the Core: Algorithms, Hardness, and Applications to Pluralistic Alignment*, `arXiv:2612.10875` (`Computer Science & Game Theory (cs.GT)`)
- **Contribution:** [#18479 — `contributions/2026-12-08_approximating_core_pluralistic_alignment/NOTE.md`](../contributions/2026-12-08_approximating_core_pluralistic_alignment/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20005` | **Verifier SHA-256:** `efd92f544d40b32dcbfdffd213a3df83a4f62cf6032021394055e60b4a6130d8`
- **Verification:** **CLEAN PASS** — `python -W error verify_approximating_core_pluralistic_alignment.py` -> `CHECKS=241`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ApproximatingCorePluralisticAlignment.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 241 exact-Q proportional-fairness 1-core KKT coalition obstacles and Taylor-bracketed alpha in (1.5819, 1.5820) incremental Nash schedules
- Formalized 20 Init-only Lean 4.36.0 theorems including coreBlockingGap_scale, etaDenom_one_complement, and welfareProduct2_monotone (ALL_ZERO_BAD)
