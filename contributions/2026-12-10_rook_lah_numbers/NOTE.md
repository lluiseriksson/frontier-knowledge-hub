# Rook interpretations of the Lah numbers (`arXiv:2612.08349`)

- **Cycle:** `#3341` | **Contrib:** `#25926` | **Sweep:** `#28912`
- **Opportunity ID:** `OPP-2026-12-10-28817`
- **Domain:** `Combinatorics (math.CO)`
- **Python Verifier (`-W error`):** [`verify_rook_lah_numbers.py`](./verify_rook_lah_numbers.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=41c84502c4261b219cf0abe64078cab6b4fe197b2a8ad00b45a939e946f03db8`
- **Lean 4.36.0 Module:** [`RookLahNumbers.lean`](./RookLahNumbers.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact rising-to-falling Lah connection formula across n=1..6 and x=-3..8 (eq:lah), brute-force non-attacking rook counts on n x (n-1) boards matching Lah(n, k) (thm:main), and Garsia-Remmel q-Lah identity for q in {2, 3} (eq:GRconn).

- Verified 3 exact-Z enumerative combinatorics suites confirming rising/falling Lah identities, n x (n-1) rook placements, and q-Lah connection polynomials
- Formalized 20 Init-only Lean 4.36.0 theorems including rook_placement_complement, gjw_linear_factor_pos, and q_lah_exponent_nonneg (ALL_ZERO_BAD)
