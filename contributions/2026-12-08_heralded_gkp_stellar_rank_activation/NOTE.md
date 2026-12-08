# Resource-Aware Optimization for Heralded GKP State Generators (`arXiv:2612.10889`)

- **Cycle:** `#1951` | **Contrib:** `#18462` | **Sweep:** `#19958`
- **Opportunity ID:** `OPP-2026-12-08-19988`
- **Domain:** `Quantum Physics & Photonic State Synthesis (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_heralded_gkp_stellar_rank_activation.py`](./verify_heralded_gkp_stellar_rank_activation.py) — `CHECKS=343`, `OVERALL: ALL PASS`, `CERT_SHA256=b77e49c3688bf56a48a4583f54b3dd59bb8002cbc339e67f240704f43815562a`
- **Lean 4.36.0 Module:** [`lean/HeraldedGkpStellarRankActivation.lean`](./lean/HeraldedGkpStellarRankActivation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Characterizes heralded photonic GKP core-state generation via active Hessian coordinates, Jacobian rank cap <= N - n_j + 1, two-mode saturation min(T, 3), and stellar parity floor N/2.

- Verified 343 exact combinatorial Fock-cutoff rank bounds, active Hessian off-diagonal pairs, and parity-locked stellar bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including concBound_anti_mono, two_mode_rank_cap, and stellar_half_floor_double (ALL_ZERO_BAD)
