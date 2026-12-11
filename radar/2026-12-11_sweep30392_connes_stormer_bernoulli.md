# Sweep #30392 — Connes-Stormer Bernoulli shifts of same entropy are isomorphic (`arXiv:2612.17299`, Cycle #3486)

- **Date:** 2026-12-11
- **Paper:** *Connes-Stormer Bernoulli shifts of same entropy are isomorphic*, `arXiv:2612.17299` (`Operator Algebras (math.OA)`)
- **Contribution:** [#27241 — `contributions/2026-12-11_connes_stormer_bernoulli/NOTE.md`](../contributions/2026-12-11_connes_stormer_bernoulli/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30297` | **Verifier SHA-256:** `58bc82c9c5388648ce5e1339790b178b8d2b016283dae31e9df0df61868f9321`
- **Verification:** **CLEAN PASS** — `python -W error verify_connes_stormer_bernoulli.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ConnesStormerBernoulli.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q operator-algebra suites confirming equal-entropy finite-base pairs & product additivity, modular odometer carries eq:mart/eq:reset, and Palm/variance sums
- Formalized 20 Init-only Lean 4.36.0 theorems including mart_euclid_carry_nat, reset_shift_conserves_sum, and product_weights_normalize (ALL_ZERO_BAD)
