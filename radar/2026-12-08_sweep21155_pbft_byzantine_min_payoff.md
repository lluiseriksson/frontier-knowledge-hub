# Sweep #21155 — An Economic Model of Consensus on Distributed Ledgers (`arXiv:2612.11166`, Cycle #2258)

- **Date:** 2026-12-08
- **Paper:** *An Economic Model of Consensus on Distributed Ledgers*, `arXiv:2612.11166` (`Distributed Ledger Game Theory & PBFT Consensus (cs.GT, econ.TH)`)
- **Contribution:** [#19194 — `contributions/2026-12-08_pbft_byzantine_min_payoff/NOTE.md`](../contributions/2026-12-08_pbft_byzantine_min_payoff/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21185` | **Verifier SHA-256:** `cb57855185069b3441a4b43aa3fa164091a78a5bd928ace9e827dd53c19daf23`
- **Verification:** **CLEAN PASS** — `python -W error verify_pbft_byzantine_min_payoff.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PbftByzantineMinPayoff.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q multiprior PBFT belief checks pinning exact commit-threshold indifference p_thresh = c/(R + c)
- Formalized 20 Init-only Lean 4.36.0 theorems including commitPayoff_eq_linear, commitPayoff_nonneg_iff_num, and commitPayoff_ge_floor (ALL_ZERO_BAD)
