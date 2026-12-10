# Sweep #25717 — Stochastic order, Scott products and retracts of dcpos (`arXiv:2612.09839`, Cycle #2816)

- **Date:** 2026-12-10
- **Paper:** *Stochastic order, Scott products and retracts of dcpos*, `arXiv:2612.09839` (`Domain Theory & Stochastic Order, Scott Products & DCPOs (math.GN, math.LO)`)
- **Contribution:** [#23206 — `contributions/2026-12-10_stochastic_order_scott_products_dcpos/NOTE.md`](../contributions/2026-12-10_stochastic_order_scott_products_dcpos/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25622` | **Verifier SHA-256:** `3bb00bd8c20a991cacc8b05902ad7cb7ce56cee8e64e741a5a6d677cedcde9b1`
- **Verification:** **CLEAN PASS** — `python -W error verify_scott_dcpo_order.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ScottOrderDCPO.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering B_F Scott-open upper-set generation, discounted rational sublaw stochastic dominance, and coproduct rank/slice measures
- Formalized 20 Init-only Lean 4.36.0 theorems including discounted_mass_sum, discounted_sublaw_le_law, and test_BF_complement_upper (ALL_ZERO_BAD)
