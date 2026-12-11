# Connes-Stormer Bernoulli shifts of same entropy are isomorphic (`arXiv:2612.17299`)

- **Cycle:** `#3486` | **Contrib:** `#27241` | **Sweep:** `#30392`
- **Opportunity ID:** `OPP-2026-12-11-30297`
- **Domain:** `Operator Algebras (math.OA)`
- **Python Verifier (`-W error`):** [`verify_connes_stormer_bernoulli.py`](./verify_connes_stormer_bernoulli.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=58bc82c9c5388648ce5e1339790b178b8d2b016283dae31e9df0df61868f9321`
- **Lean 4.36.0 Module:** [`ConnesStormerBernoulli.lean`](./ConnesStormerBernoulli.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact dyadic Shannon entropy equivalence between 4-letter uniform (1/4)^4 and 5-letter (1/2, (1/8)^4) Connes-Stormer Bernoulli shifts (H = 2 bits) & product entropy additivity (cor:product), modular carry identity eq:mart & reset eq:reset, and Palm return weight eq:palm.

- Verified 3 exact-Q operator-algebra suites confirming equal-entropy finite-base pairs & product additivity, modular odometer carries eq:mart/eq:reset, and Palm/variance sums
- Formalized 20 Init-only Lean 4.36.0 theorems including mart_euclid_carry_nat, reset_shift_conserves_sum, and product_weights_normalize (ALL_ZERO_BAD)
