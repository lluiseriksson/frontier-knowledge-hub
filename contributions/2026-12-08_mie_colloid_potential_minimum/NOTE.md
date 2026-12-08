# Order-to-disorder transition in 2D polydisperse colloids (`arXiv:2612.11225`)

- **Cycle:** `#2226` | **Contrib:** `#18892` | **Sweep:** `#20678`
- **Opportunity ID:** `OPP-2026-12-08-20708`
- **Domain:** `2D Polydisperse Colloids & Mie (64,32) Potentials (cond-mat.soft)`
- **Python Verifier (`-W error`):** [`verify_mie_colloid_potential_minimum.py`](./verify_mie_colloid_potential_minimum.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=35f88a5a4e72a66eaa5b405877056cf54418a49b1c36216bf550ec39dd265a24`
- **Lean 4.36.0 Module:** [`lean/MieColloidPotentialMinimum.lean`](./lean/MieColloidPotentialMinimum.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact square completion 4(u^2 - u) + 1 = (2u - 1)^2 >= 0 proving WCA Mie (64,32) potential non-negativity and cutoff vanishing.

- Verified 3 exact-Q colloidal Mie (64,32) regimes confirming U(r_c) = 0 at u = 1/2 and non-negative repulsive energy everywhere
- Formalized 20 Init-only Lean 4.36.0 theorems including mieScaled_eq_square, mieScaled_cutoff_zero, and mieScaled_mono_hardcore (ALL_ZERO_BAD)
