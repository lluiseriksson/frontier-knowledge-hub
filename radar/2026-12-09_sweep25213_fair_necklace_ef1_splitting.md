# Sweep #25213 — Fair splitting of necklaces with valued beads (`arXiv:2612.09956`, Cycle #2757)

- **Date:** 2026-12-09
- **Paper:** *Fair splitting of necklaces with valued beads*, `arXiv:2612.09956` (`Combinatorics & Fair Division, Valued Necklace EF1 Splitting (math.CO)`)
- **Contribution:** [#22777 — `contributions/2026-12-09_fair_necklace_ef1_splitting/NOTE.md`](../contributions/2026-12-09_fair_necklace_ef1_splitting/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25118` | **Verifier SHA-256:** `748b430aa4bf5189270d78cee8ee93d787dd0897f367ec8ee6cfa29c0b561e64`
- **Verification:** **CLEAN PASS** — `python -W error verify_fair_necklace_ef1.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FairNecklaceEF1Splitting.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Z/Q suites over t=2,3 equitable EF1 necklaces, 10-bead 2-color fair cuts (exact 15=15 split), and bounded exchange gaps (8)
- Formalized 20 Init-only Lean 4.36.0 theorems including swap_conserves_total_value, swap_diff_formula, and exchange_bound_lower_flip (ALL_ZERO_BAD)
