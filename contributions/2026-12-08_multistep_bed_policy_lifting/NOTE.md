# Beyond Terminal Objectives: Bayesian Experimental Design with Multistep Actions & Losses (`arXiv:2612.11654`)

- **Cycle:** `#2087` | **Contrib:** `#18753` | **Sweep:** `#20539`
- **Opportunity ID:** `OPP-2026-12-08-20569`
- **Domain:** `Bayesian Experimental Design & Multistep Risk (stat.ML, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_multistep_bed_policy_lifting.py`](./verify_multistep_bed_policy_lifting.py) — `CHECKS=2`, `OVERALL: ALL PASS`, `CERT_SHA256=5ef73a81e57438036474b1bdcc7f18fce002fc5ce7b643534a0cb72bd745a6e2`
- **Lean 4.36.0 Module:** [`lean/MultistepBedPolicyLifting.lean`](./lean/MultistepBedPolicyLifting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact pointwise multistep EFL_{ell, lambda} = inf_{pi_a} E[L_{ell, lambda}] policy lifting equivalence and Blackwell risk subadditivity.

- Verified 2 exact-Q 2-step binary experiment decision trees confirming Blackwell risk reduction and policy lifting optimality
- Formalized 20 Init-only Lean 4.36.0 theorems including minRisk2_split_subadd, trajLoss2_scale, and minRisk2_mono (ALL_ZERO_BAD)
