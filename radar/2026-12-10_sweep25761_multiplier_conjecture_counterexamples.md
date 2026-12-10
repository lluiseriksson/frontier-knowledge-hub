# Sweep #25761 — Five infinite families of counterexamples to the multiplier conjecture (`arXiv:2612.09665`, Cycle #2860)

- **Date:** 2026-12-10
- **Paper:** *Five infinite families of counterexamples to the multiplier conjecture*, `arXiv:2612.09665` (`Combinatorics & Algebraic Design Theory, Difference Sets (math.CO)`)
- **Contribution:** [#23250 — `contributions/2026-12-10_multiplier_conjecture_counterexamples/NOTE.md`](../contributions/2026-12-10_multiplier_conjecture_counterexamples/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25666` | **Verifier SHA-256:** `936a5e863089a1db1d9983882faa6f6436d0a296b2b4687f0707e4d884508742`
- **Verification:** **CLEAN PASS** — `python -W error verify_multiplier_counterexamples.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MultiplierCounterexamples.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-integer/Q suites covering McF family (q=3,d=1) parameters for m=2,3,4, arithmetic conditions when q nmid m vs m=3 failure, and Ionin base expansion
- Formalized 20 Init-only Lean 4.36.0 theorems including sym_design_balance_identity, ionin_m2_h_identity, and smallest_counterexample_design_eq (ALL_ZERO_BAD)
