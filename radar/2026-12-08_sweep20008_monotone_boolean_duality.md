# Sweep #20008 — Monotone Boolean Duality Testing in N^{O(sqrt(log N/log log N))} Time (`arXiv:2612.11633`, Cycle #2001)

- **Date:** 2026-12-08
- **Paper:** *Monotone Boolean Duality Testing in N^{O(sqrt(log N/log log N))} Time*, `arXiv:2612.11633` (`Computational Complexity & Monotone Hypergraphs (cs.CC)`)
- **Contribution:** [#18512 — `contributions/2026-12-08_monotone_boolean_duality/NOTE.md`](../contributions/2026-12-08_monotone_boolean_duality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20038` | **Verifier SHA-256:** `9031e3e4b8df6d85848cc037a90019e13af23f02d5cd8cd77e4e5772aee50dba`
- **Verification:** **CLEAN PASS** — `python -W error verify_monotone_boolean_duality.py` -> `CHECKS=8`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MonotoneBooleanDuality.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 8 exact combinatorial minimal-hitting-set dualizations (K3, C4, K4, P4), incomplete-witness separations, and input-size bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including predictor_weight_le_size_minus_two, de_morgan_and_or, and dualFlip_involutive (ALL_ZERO_BAD)
