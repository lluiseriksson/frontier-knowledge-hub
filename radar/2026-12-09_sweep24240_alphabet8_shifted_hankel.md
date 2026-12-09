# Sweep #24240 — A sequence over an integer alphabet of size 8 with all nonzero shifted Hankel determinants (`arXiv:2612.10148`, Cycle #2674)

- **Date:** 2026-12-09
- **Paper:** *A sequence over an integer alphabet of size 8 with all nonzero shifted Hankel determinants*, `arXiv:2612.10148` (`Combinatorics & Number Theory, Automatic Sequences & Hankel Determinants (math.CO, cs.DM, math.NT)`)
- **Contribution:** [#21909 — `contributions/2026-12-09_alphabet8_shifted_hankel/NOTE.md`](../contributions/2026-12-09_alphabet8_shifted_hankel/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24145` | **Verifier SHA-256:** `bcabc274f0e592784a1cd1232015f46fe775d5670b6d60ffc63f85a85961dace`
- **Verification:** **CLEAN PASS** — `python -W error verify_alphabet8_shifted_hankel.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true Alphabet8ShiftedHankel.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-integer Bareiss shifted Hankel determinant suites h_i^a(n) != 0 (n=1..6, i=0..11) and 8-letter alphabet {431,434,437,438,444,445,448,451}
- Formalized 20 Init-only Lean 4.36.0 theorems including alphabet_lower_bound, alphabet_upper_bound, and hankel2_pos_det_from_strict_valley (ALL_ZERO_BAD)
