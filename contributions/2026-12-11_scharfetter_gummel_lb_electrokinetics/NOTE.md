# Strong ion partitioning at diffuse liquid-liquid interfaces in lattice-Boltzmann electrokinetics (`arXiv:2612.17116`)

- **Cycle:** `#3601` | **Contrib:** `#27716` | **Sweep:** `#30952`
- **Opportunity ID:** `OPP-2026-12-11-30412`
- **Domain:** `Computational Physics (physics.comp-ph); Soft Condensed Matter (cond-mat.soft)`
- **Python Verifier (`-W error`):** [`verify_scharfetter_gummel_lb_electrokinetics.py`](./verify_scharfetter_gummel_lb_electrokinetics.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=058f073789b0aa20e27173de68c25c80b45fe9cdfb3609657cc84edec8bff0d9`
- **Lean 4.36.0 Module:** [`ScharfetterGummelLbElectrokinetics.lean`](./ScharfetterGummelLbElectrokinetics.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Scharfetter-Gummel & harmonic lattice-Boltzmann ion partitioning fluxes across diffuse 4-cell interfaces up to 30 k_B T (eq:disc-general, eq:disc-harmonic, eq:disc-sg, eq:model-phi): exact harmonic sum a+b=2, Boltzmann equilibrium detailed balance nc*b = nnb*a, and momentum-conserving ion/fluid force cancellation.

- Verified 3 exact-Q LB-electrokinetics suites confirming harmonic link weights, diffuse interface order parameter [-1,1], and exact transfer-force cancellation
- Formalized 20 Init-only Lean 4.36.0 theorems including detailed_balance_cleared, harmonic_weights_sum_two, and diffusivity_cfl_step_bound (ALL_ZERO_BAD)
