# Approximation Algorithms for Facility Activation Sequencing (`arXiv:2612.08916`)

- **Cycle:** `#3151` | **Contrib:** `#25041` | **Sweep:** `#27832`
- **Opportunity ID:** `OPP-2026-12-10-27737`
- **Domain:** `Data Structures and Algorithms (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_facility_activation_sequencing.py`](./verify_facility_activation_sequencing.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e525dc707875fa0173735a5248922102d5c4c944dc88004f709ba7e0b48d4155`
- **Lean 4.36.0 Module:** [`FacilityActivationSequencing.lean`](./FacilityActivationSequencing.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies min-max bucket LP feasibility eq:mm-cap/assign/link and conversion lem:mm-bucket-to-real, kernel transform Weierstrass product bounds eq:kernel-transform, and min-sum ratio minimum (beta+1)*beta/(beta-1) < 6.

- Verified 3 exact-Q LP rounding suites confirming capacity-assignment feasibility, complementary miss-probability bounds, and F(5/2) = 35/6 < 6 tentative-conversion ratio
- Formalized 20 Init-only Lean 4.36.0 theorems including min_sum_ratio_six_identity, weierstrass_complement_sq_bound, and miss_prob_unit_bound (ALL_ZERO_BAD)
