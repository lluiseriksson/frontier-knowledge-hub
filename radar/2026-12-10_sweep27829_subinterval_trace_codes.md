# Sweep #27829 — Spectrally Optimized Subinterval Trace Codes (`arXiv:2612.08923`, Cycle #3148)

- **Date:** 2026-12-10
- **Paper:** *Spectrally Optimized Subinterval Trace Codes*, `arXiv:2612.08923` (`Information Theory (cs.IT)`)
- **Contribution:** [#25038 — `contributions/2026-12-10_subinterval_trace_codes/NOTE.md`](../contributions/2026-12-10_subinterval_trace_codes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27734` | **Verifier SHA-256:** `73fc72020bbc320f930d10e01a27c2d60cccb522424bdcc2baba4d582015c5da`
- **Verification:** **CLEAN PASS** — `python -W error verify_subinterval_trace_codes.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SubintervalTraceCodes.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact coding-theory suites confirming exhaustive N_t(M,k) subset counts, disjoint Z_7/Z_15/Z_31 cyclotomic cosets, and balanced 8/8 GF(16) binary trace
- Formalized 20 Init-only Lean 4.36.0 theorems including disjoint_subinterval_gap, trace_half_space_split, and subinterval_length_pos (ALL_ZERO_BAD)
