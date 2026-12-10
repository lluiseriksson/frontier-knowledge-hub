# Stochastic order, Scott products and retracts of dcpos (`arXiv:2612.09839`)

- **Cycle:** `#2816` | **Contrib:** `#23206` | **Sweep:** `#25717`
- **Opportunity ID:** `OPP-2026-12-10-25622`
- **Domain:** `Domain Theory & Stochastic Order, Scott Products & DCPOs (math.GN, math.LO)`
- **Python Verifier (`-W error`):** [`verify_scott_dcpo_order.py`](./verify_scott_dcpo_order.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3bb00bd8c20a991cacc8b05902ad7cb7ce56cee8e64e741a5a6d677cedcde9b1`
- **Lean 4.36.0 Module:** [`lean/ScottOrderDCPO.lean`](./lean/ScottOrderDCPO.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Scott-open B_F = K minus down(F) exhausts all 6 upper sets on 4-elem diamond, discounted rational sublaw monotonicity D_n(b) <=_st p, and coproduct rank 5 & disintegration 67/140.

- Verified 3 exact-Q suites covering B_F Scott-open upper-set generation, discounted rational sublaw stochastic dominance, and coproduct rank/slice measures
- Formalized 20 Init-only Lean 4.36.0 theorems including discounted_mass_sum, discounted_sublaw_le_law, and test_BF_complement_upper (ALL_ZERO_BAD)
