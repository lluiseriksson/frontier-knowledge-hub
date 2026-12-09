# A sequence over an integer alphabet of size 8 with all nonzero shifted Hankel determinants (`arXiv:2612.10148`)

- **Cycle:** `#2674` | **Contrib:** `#21909` | **Sweep:** `#24240`
- **Opportunity ID:** `OPP-2026-12-09-24145`
- **Domain:** `Combinatorics & Number Theory, Automatic Sequences & Hankel Determinants (math.CO, cs.DM, math.NT)`
- **Python Verifier (`-W error`):** [`verify_alphabet8_shifted_hankel.py`](./verify_alphabet8_shifted_hankel.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=bcabc274f0e592784a1cd1232015f46fe775d5670b6d60ffc63f85a85961dace`
- **Lean 4.36.0 Module:** [`lean/Alphabet8ShiftedHankel.lean`](./lean/Alphabet8ShiftedHankel.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Shallit 2-automatic sequence coding a_j = 441 + 7*c_j + 3*c_{j+1} over {431..451} and Bareiss exact shifted Hankel determinants h_i(n) != 0.

- Verified 3 exact-integer Bareiss shifted Hankel determinant suites h_i^a(n) != 0 (n=1..6, i=0..11) and 8-letter alphabet {431,434,437,438,444,445,448,451}
- Formalized 20 Init-only Lean 4.36.0 theorems including alphabet_lower_bound, alphabet_upper_bound, and hankel2_pos_det_from_strict_valley (ALL_ZERO_BAD)
