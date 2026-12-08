# Sweep #19338 — A Note on IYB Groups (`arXiv:2612.11565`, Cycle #1776)

- **Date:** 2026-12-08
- **Paper:** *A Note on IYB Groups*, `arXiv:2612.11565` (`Group Theory & Quantum Yang-Baxter Braces (math.GR)`)
- **Contribution:** [#17947 — `contributions/2026-12-08_iyb_groups_order_384/NOTE.md`](../contributions/2026-12-08_iyb_groups_order_384/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19368` | **Verifier SHA-256:** `6e45b9e817853b3f4075d58bf94e3b8d3ac397acc8a30fb1684f4d59411af10a`
- **Verification:** **CLEAN PASS** — `python -W error verify_iyb_groups_order_384.py` -> `CHECKS=7`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true IybGroupsOrder384.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Constructed the full 243-element class-3 3-group P with exact D_4 semidirect action (|G|=1944) and proved |C_P(r)|=3, C_P(s) exponent 3, and C_P(rs) ~= C_9 (exponent 9)
- Formalized 20 Init-only Lean 4.36.0 theorems for 384 = 128*3 and 1944 = 243*8 factorizations, Hall coprimality, centralizer separation, and additive brace reduction (ALL_ZERO_BAD)
