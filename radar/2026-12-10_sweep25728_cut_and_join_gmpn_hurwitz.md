# Sweep #25728 — Cut-and-join equations for G(m,p,n) (`arXiv:2612.09822`, Cycle #2827)

- **Date:** 2026-12-10
- **Paper:** *Cut-and-join equations for G(m,p,n)*, `arXiv:2612.09822` (`Algebraic Combinatorics & Reflection Groups, G(m,p,n) Hurwitz Numbers (math.CO)`)
- **Contribution:** [#23217 — `contributions/2026-12-10_cut_and_join_gmpn_hurwitz/NOTE.md`](../contributions/2026-12-10_cut_and_join_gmpn_hurwitz/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25633` | **Verifier SHA-256:** `f7d4ce63b6fec7f4429ad00ab491e8aeeb59c9f2507495cbaba5abe1dbab25c6`
- **Verification:** **CLEAN PASS** — `python -W error verify_cut_and_join_gmpn.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CutAndJoinGmpn.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering G(m,p,n) index and reflection enumeration, Read splitting divisor & eigenspace thresholds p_k, and wreath/rescaled CJ weights
- Formalized 20 Init-only Lean 4.36.0 theorems including reflection_count_even, cut_weight_rescaling, eigenspace_threshold_dvd, and read_split_dvd_bound (ALL_ZERO_BAD)
