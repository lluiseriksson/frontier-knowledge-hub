# AdaptivePQC: Human-Centered Adaptive Cryptographic Discovery for Trustworthy Post-Quantum Readiness Assessment (`arXiv:2612.09245`)

- **Cycle:** `#3038` | **Contrib:** `#24553` | **Sweep:** `#27274`
- **Opportunity ID:** `OPP-2026-12-10-27179`
- **Domain:** `Cryptography and Security (cs.CR)`
- **Python Verifier (`-W error`):** [`verify_adaptive_pqc.py`](./verify_adaptive_pqc.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1222ab096a0196ae68e18e150d0770b0ae5a046e9bbaa2227318cee568757322`
- **Lean 4.36.0 Module:** [`AdaptivePQCMosca.lean`](./AdaptivePQCMosca.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies organizational risk high-watermark lattice monotonicity eq:rho / eq:rx / eq:hwm, 3-valued Mosca HNDL monotonicity l_d + mu >= Q eq:mosca, and normalized priority scoring weights 40+25+15+20 = 100 eq:score plus FSR eq:falsesafe.

- Verified 3 exact rational/combinatorial suites covering PQC severity lattices, Mosca HNDL temporal inequalities, and priority scoring weights
- Formalized 20 Init-only Lean 4.36.0 theorems including priority_score_upper_100, mosca_hndl_monotone, and high_watermark_monotone (ALL_ZERO_BAD)
