# Sweep #19334 — Nonconservativity of CT^- over PS (`arXiv:2612.11590`, Cycle #1772)

- **Date:** 2026-12-08
- **Paper:** *Nonconservativity of CT^- over PS*, `arXiv:2612.11590` (`Mathematical Logic & Proof Theory (math.LO)`)
- **Contribution:** [#17943 — `contributions/2026-12-08_nonconservativity_ct_minus_ps/NOTE.md`](../contributions/2026-12-08_nonconservativity_ct_minus_ps/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19364` | **Verifier SHA-256:** `21b5f47eba78ccb465aca4d058b88f7ba15625c5d8358f3a5e981f7e198e4262`
- **Verification:** **CLEAN PASS** — `python -W error verify_nonconservativity_ct_minus_ps.py` -> `CHECKS=83`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NonconservativityCtMinusPs.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact selector index schedules Case 1/2/3 across n = c! blocks, pairwise disjointness on 0 <= r < m, and endpoint containment <= 2n
- Formalized 20 Init-only Lean 4.36.0 theorems covering period-matching identities, selector upper bounds, and factorial growth separations (ALL_ZERO_BAD)
