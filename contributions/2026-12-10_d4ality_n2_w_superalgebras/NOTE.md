# D_4-ality of N=2 W-superalgebras (`arXiv:2612.08865`)

- **Cycle:** `#3177` | **Contrib:** `#25432` | **Sweep:** `#28303`
- **Opportunity ID:** `OPP-2026-12-10-28208`
- **Domain:** `Mathematical Physics / Representation Theory (math-ph; math.RT)`
- **Python Verifier (`-W error`):** [`verify_d4ality_n2_w_superalgebras.py`](./verify_d4ality_n2_w_superalgebras.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b3056b591a3e624336d56458de5fb73b1b0da52715e2dd69beec001b59f0ef69`
- **Lean 4.36.0 Module:** [`D4alityN2WSuperalgebras.lean`](./D4alityN2WSuperalgebras.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies S_3 triality orbit on Y-algebra level ratio psi - 1 = e_3/e_1 eq:triality, shifted Kac-Moody Feigin-Frenkel involution k' + h^vee = -(k + h^vee) eq: affine level shifted, and hook partition rank sums eq: reduction by partition.

- Verified 3 exact-Q W-superalgebra suites confirming size-6 S_3 Mobius triality orbits, sl(N|M) dual Coxeter Feigin-Frenkel pairing, and hook partition rank conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including eps_triality_sum_inv, dual_coxeter_ff_sum, and hook_partition_dim_sum (ALL_ZERO_BAD)
