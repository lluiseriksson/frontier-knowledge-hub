# Sweep #19848 — Anderson-Weber Is Not Asymptotically Optimal for Symmetric Rendezvous on Complete Graphs (`arXiv:2612.11388`, Cycle #1841)

- **Date:** 2026-12-08
- **Paper:** *Anderson-Weber Is Not Asymptotically Optimal for Symmetric Rendezvous on Complete Graphs*, `arXiv:2612.11388` (`Stochastic Operations Research & Graph Games (math.OC)`)
- **Contribution:** [#18352 — `contributions/2026-12-08_anderson_weber_symmetric_rendezvous/NOTE.md`](../contributions/2026-12-08_anderson_weber_symmetric_rendezvous/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19878` | **Verifier SHA-256:** `e7438b92ab561b21f7388b7970f9071ce9930e0a9d5a3c9976b9fa245955462c`
- **Verification:** **CLEAN PASS** — `python -W error verify_anderson_weber_symmetric_rendezvous.py` -> `CHECKS=10`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AndersonWeberSymmetricRendezvous.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Taylor-bracketed complement-product lower bounds prod(1-p_i) - (1-z) >= (z-s) C(z), coincidence C(1) = K(1) = e^{-1}, and certificate > 0.81
- Formalized 20 Init-only Lean 4.36.0 theorems for Anderson-Weber gap separation, mixed-product monotonicity, and complement-product bounds (ALL_ZERO_BAD)
