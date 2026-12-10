# Fair splitting of necklaces with valued beads (`arXiv:2612.09956`)

- **Cycle:** `#2757` | **Contrib:** `#22777` | **Sweep:** `#25213`
- **Opportunity ID:** `OPP-2026-12-09-25118`
- **Domain:** `Combinatorics & Fair Division, Valued Necklace EF1 Splitting (math.CO)`
- **Python Verifier (`-W error`):** [`verify_fair_necklace_ef1.py`](./verify_fair_necklace_ef1.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=748b430aa4bf5189270d78cee8ee93d787dd0897f367ec8ee6cfa29c0b561e64`
- **Lean 4.36.0 Module:** [`lean/FairNecklaceEF1Splitting.lean`](./lean/FairNecklaceEF1Splitting.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies t=2,3 EF1 valued splittings (19 vs 17; [15,14,16]), exact 2-color 2-cut fair splitting ([0,5), 15 vs 15), and bounded exchange steps.

- Verified 3 exact-Z/Q suites over t=2,3 equitable EF1 necklaces, 10-bead 2-color fair cuts (exact 15=15 split), and bounded exchange gaps (8)
- Formalized 20 Init-only Lean 4.36.0 theorems including swap_conserves_total_value, swap_diff_formula, and exchange_bound_lower_flip (ALL_ZERO_BAD)
