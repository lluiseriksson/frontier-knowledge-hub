# Bounds and extremal structure of codes with consecutive even distances in Hamming spaces (`arXiv:2612.10234`)

- **Cycle:** `#2645` | **Contrib:** `#21880` | **Sweep:** `#24211`
- **Opportunity ID:** `OPP-2026-12-09-24116`
- **Domain:** `Combinatorics & Information Theory, Hamming Codes (math.CO, cs.IT)`
- **Python Verifier (`-W error`):** [`verify_even_distance_hamming_ball_bounds.py`](./verify_even_distance_hamming_ball_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fbb65aef308de4f8f196054fc566c08195ff5dc98cee9ec1aed74ba03499d639`
- **Lean 4.36.0 Module:** [`lean/EvenDistanceHammingBallBounds.lean`](./lean/EvenDistanceHammingBallBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies parity-extension distance identity d_H(phi(u), phi(v)) = h + (h mod 2) = 2*ceil(h/2), Kleitman diameter bounds, and A_2(n, D_t) phase transition.

- Verified 3 exact-integer parity-extension doubling, Kleitman diameter bound monotonicity, and D_t threshold A_2(2t+2, t) = 2^(2t) checks
- Formalized 20 Init-only Lean 4.36.0 theorems including parity_lift_odd_matches_two_ceil, subcrit_below_threshold, and crit_half_sum_rule (ALL_ZERO_BAD)
