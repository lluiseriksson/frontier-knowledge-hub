# An Economic Model of Consensus on Distributed Ledgers (`arXiv:2612.11166`)

- **Cycle:** `#2258` | **Contrib:** `#19194` | **Sweep:** `#21155`
- **Opportunity ID:** `OPP-2026-12-08-21185`
- **Domain:** `Distributed Ledger Game Theory & PBFT Consensus (cs.GT, econ.TH)`
- **Python Verifier (`-W error`):** [`verify_pbft_byzantine_min_payoff.py`](./verify_pbft_byzantine_min_payoff.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cb57855185069b3441a4b43aa3fa164091a78a5bd928ace9e827dd53c19daf23`
- **Lean 4.36.0 Module:** [`lean/PbftByzantineMinPayoff.lean`](./lean/PbftByzantineMinPayoff.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Byzantine epsilon-contamination worst-case commit utility p_R*R - (1 - p_R)*c = p_R*(R+c) - c and sharp consensus threshold p_R >= c/(R+c).

- Verified 3 exact-Q multiprior PBFT belief checks pinning exact commit-threshold indifference p_thresh = c/(R + c)
- Formalized 20 Init-only Lean 4.36.0 theorems including commitPayoff_eq_linear, commitPayoff_nonneg_iff_num, and commitPayoff_ge_floor (ALL_ZERO_BAD)
