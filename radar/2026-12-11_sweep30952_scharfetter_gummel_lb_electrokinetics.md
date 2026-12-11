# Sweep #30952 — Strong ion partitioning at diffuse liquid-liquid interfaces in lattice-Boltzmann electrokinetics (`arXiv:2612.17116`, Cycle #3601)

- **Date:** 2026-12-11
- **Paper:** *Strong ion partitioning at diffuse liquid-liquid interfaces in lattice-Boltzmann electrokinetics*, `arXiv:2612.17116` (`Computational Physics (physics.comp-ph); Soft Condensed Matter (cond-mat.soft)`)
- **Contribution:** [#27716 — `contributions/2026-12-11_scharfetter_gummel_lb_electrokinetics/NOTE.md`](../contributions/2026-12-11_scharfetter_gummel_lb_electrokinetics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30412` | **Verifier SHA-256:** `058f073789b0aa20e27173de68c25c80b45fe9cdfb3609657cc84edec8bff0d9`
- **Verification:** **CLEAN PASS** — `python -W error verify_scharfetter_gummel_lb_electrokinetics.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ScharfetterGummelLbElectrokinetics.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q LB-electrokinetics suites confirming harmonic link weights, diffuse interface order parameter [-1,1], and exact transfer-force cancellation
- Formalized 20 Init-only Lean 4.36.0 theorems including detailed_balance_cleared, harmonic_weights_sum_two, and diffusivity_cfl_step_bound (ALL_ZERO_BAD)
