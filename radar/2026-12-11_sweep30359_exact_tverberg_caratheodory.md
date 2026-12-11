# Sweep #30359 — Exact Tverberg Partitions and Colorful Caratheodory in Polynomial Time (`arXiv:2612.17339`, Cycle #3453)

- **Date:** 2026-12-11
- **Paper:** *Exact Tverberg Partitions and Colorful Caratheodory in Polynomial Time*, `arXiv:2612.17339` (`Data Structures and Algorithms (cs.DS)`)
- **Contribution:** [#27208 — `contributions/2026-12-11_exact_tverberg_caratheodory/NOTE.md`](../contributions/2026-12-11_exact_tverberg_caratheodory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30264` | **Verifier SHA-256:** `2d14cb8ecd8be94782b6455aca3b534a9745db5413f93c059ac07511c5ce82e7`
- **Verification:** **CLEAN PASS** — `python -W error verify_exact_tverberg_caratheodory.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ExactTverbergCaratheodory.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q computational-geometry suites confirming eq:TR3/TR7 dimension reduction, an exact 7-point 3-part rational Tverberg certificate, and eq:TR1 split decoding
- Formalized 20 Init-only Lean 4.36.0 theorems including tr3_tr7_dimension_identity, tr1_decode_t1_u0_coord, and threshold_strict_above_two_parts (ALL_ZERO_BAD)
