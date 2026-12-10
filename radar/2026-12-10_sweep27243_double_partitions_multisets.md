# Sweep #27243 — Multisets of partitions, or, double partitions (`arXiv:2612.09320`, Cycle #3007)

- **Date:** 2026-12-10
- **Paper:** *Multisets of partitions, or, double partitions*, `arXiv:2612.09320` (`Combinatorics & Integer Partitions (math.CO)`)
- **Contribution:** [#24522 — `contributions/2026-12-10_double_partitions_multisets/NOTE.md`](../contributions/2026-12-10_double_partitions_multisets/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27148` | **Verifier SHA-256:** `84db46dc84ea7d97f6405a4021c3d979c5af48e7e4365e26a6c5155c5c1f3108`
- **Verification:** **CLEAN PASS** — `python -W error verify_double_partitions.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DoublePartitionsMultisets.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact combinatorial suites matching Burnside cycle-index formulas (1/2)*(f_1^-2 + f_2^-1) and (1/6)*... against exhaustive enumerations
- Formalized 20 Init-only Lean 4.36.0 theorems including unordered_pair_double_count, burnside_s3_divisible_ident, and mex_parity_split (ALL_ZERO_BAD)
