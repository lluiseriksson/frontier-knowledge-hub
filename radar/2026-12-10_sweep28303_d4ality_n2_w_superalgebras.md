# Sweep #28303 — D_4-ality of N=2 W-superalgebras (`arXiv:2612.08865`, Cycle #3177)

- **Date:** 2026-12-10
- **Paper:** *D_4-ality of N=2 W-superalgebras*, `arXiv:2612.08865` (`Mathematical Physics / Representation Theory (math-ph; math.RT)`)
- **Contribution:** [#25432 — `contributions/2026-12-10_d4ality_n2_w_superalgebras/NOTE.md`](../contributions/2026-12-10_d4ality_n2_w_superalgebras/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28208` | **Verifier SHA-256:** `b3056b591a3e624336d56458de5fb73b1b0da52715e2dd69beec001b59f0ef69`
- **Verification:** **CLEAN PASS** — `python -W error verify_d4ality_n2_w_superalgebras.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true D4alityN2WSuperalgebras.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q W-superalgebra suites confirming size-6 S_3 Mobius triality orbits, sl(N|M) dual Coxeter Feigin-Frenkel pairing, and hook partition rank conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including eps_triality_sum_inv, dual_coxeter_ff_sum, and hook_partition_dim_sum (ALL_ZERO_BAD)
